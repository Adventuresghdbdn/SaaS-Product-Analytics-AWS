# 1. User Plan Distribution
SELECT
    plan,
    COUNT(*) AS total_users
FROM saas_analytics.users
GROUP BY plan
ORDER BY total_users DESC;


# 2. Monthly Recurring Revenue (MRR)
SELECT
    SUM(monthly_amount) AS total_mrr
FROM saas_analytics.subscriptions
WHERE status = 'active';

# 3. Churn Rate
SELECT
    COUNT(CASE WHEN status = 'cancelled' THEN 1 END) * 100.0
    / COUNT(*) AS churn_rate
FROM saas_analytics.subscriptions;