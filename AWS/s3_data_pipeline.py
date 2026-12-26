import os
import boto3
import pandas as pd

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BUCKET = "saas-product-analytics-aws-2026"
REGION = "us-east-1"

DATA_DIR = os.path.expanduser("~/saas-analytics/data")
OUTPUT_DIR = os.path.expanduser("~/saas-analytics/processed")

os.makedirs(OUTPUT_DIR, exist_ok=True)

s3 = boto3.client("s3", region_name=REGION)


# --------------------------------------------------
# DATE CONVERSION
# SQL TRY_CONVERT styles: 23, 101, 105
# --------------------------------------------------

def clean_date(series):
    formats = ["%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y"]

    result = pd.Series(pd.NaT, index=series.index, dtype="datetime64[ns]")

    for fmt in formats:
        parsed = pd.to_datetime(series, format=fmt, errors="coerce")
        result = result.fillna(parsed)

    return result


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

print("\nLoading raw CSV files...")

users = pd.read_csv(f"{DATA_DIR}/users.csv")
sessions = pd.read_csv(f"{DATA_DIR}/sessions.csv")
features = pd.read_csv(f"{DATA_DIR}/feature_usage.csv")
subscriptions = pd.read_csv(f"{DATA_DIR}/subscriptions.csv")

print("Raw data loaded successfully.")


# --------------------------------------------------
# USERS CLEANING
# --------------------------------------------------

print("\nCleaning users...")

users["plan_type"] = users["plan_type"].str.strip().str.lower()
users["plan_type"] = users["plan_type"].fillna("free")

users["acquisition_channel"] = (
    users["acquisition_channel"].fillna("unknown")
)

users["signup_date_clean"] = clean_date(users["signup_date"])


# --------------------------------------------------
# SESSIONS CLEANING
# --------------------------------------------------

print("\nCleaning sessions...")

sessions["device_type"] = sessions["device_type"].fillna("unknown")

sessions["date_clean"] = clean_date(sessions["date"])

sessions["duration_minutes"] = sessions["duration_minutes"].fillna(61)

# Keep lowest session_id for each user + raw date + device
sessions = sessions.sort_values("session_id")

sessions = sessions.drop_duplicates(
    subset=["user_id", "date", "device_type"],
    keep="first"
)


# --------------------------------------------------
# FEATURE USAGE CLEANING
# --------------------------------------------------

print("\nCleaning feature usage...")

features["date_clean"] = clean_date(features["date"])

features["usage_count"] = features["usage_count"].fillna(25)

# Preserve SQL logic: retain rows with minimum usage_count
duplicate_groups = ["user_id", "feature_name", "date"]

minimum_usage = features.groupby(
    duplicate_groups,
    dropna=False
)["usage_count"].transform("min")

duplicate_mask = features.duplicated(
    subset=duplicate_groups,
    keep=False
)

features = features[
    (~duplicate_mask) | (features["usage_count"] == minimum_usage)
].copy()


# --------------------------------------------------
# SUBSCRIPTIONS CLEANING
# --------------------------------------------------

print("\nCleaning subscriptions...")

subscriptions["plan_start_clean"] = clean_date(
    subscriptions["plan_start_date"]
)

subscriptions["plan_end_clean"] = clean_date(
    subscriptions["plan_end_date"]
)

subscriptions["churned"] = (
    subscriptions["churned"].str.strip().str.upper()
)

subscriptions["churned"] = subscriptions["churned"].fillna("N")

# Map each user to their cleaned plan type
user_plans = users.set_index("user_id")["plan_type"]

plan_types = subscriptions["user_id"].map(user_plans)

free_mask = subscriptions["MRR"].isna() & (plan_types == "free")
paid_mask = subscriptions["MRR"].isna() & (plan_types == "paid")

subscriptions.loc[free_mask, "MRR"] = 0
subscriptions.loc[paid_mask, "MRR"] = 59

subscriptions["MRR"] = subscriptions["MRR"].fillna(0)


# --------------------------------------------------
# SAVE AS PARQUET
# --------------------------------------------------

print("\nSaving cleaned datasets as Parquet...")

datasets = {
    "users": users,
    "sessions": sessions,
    "feature_usage": features,
    "subscriptions": subscriptions
}

for name, df in datasets.items():

    local_path = f"{OUTPUT_DIR}/{name}.parquet"

    df.to_parquet(local_path, index=False)

    s3_key = f"processed/{name}.parquet"

    s3.upload_file(local_path, BUCKET, s3_key)

    print(f"{name}: {len(df):,} rows uploaded to s3://{BUCKET}/{s3_key}")


# --------------------------------------------------
# FINAL VALIDATION
# --------------------------------------------------

print("\n========== PIPELINE SUMMARY ==========")

for name, df in datasets.items():
    print(f"{name}: {len(df):,} rows | {len(df.columns)} columns")

print("\nPipeline completed successfully!")
