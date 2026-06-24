
SELECT scheme_name, fund_house, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

SELECT amfi_code,
       strftime('%Y-%m', date) AS month,
       ROUND(AVG(nav), 4) AS avg_nav
FROM fact_nav
GROUP BY amfi_code, month
ORDER BY amfi_code, month;

SELECT strftime('%Y-%m', transaction_date) AS month,
       SUM(amount_inr) AS total_sip_inflow
FROM fact_transactions
WHERE transaction_type = 'Sip'
GROUP BY month
ORDER BY month;

SELECT state,
       COUNT(*) AS total_transactions,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

SELECT scheme_name, fund_house, expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

SELECT scheme_name, fund_house, return_3yr_pct
FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;

SELECT transaction_type,
       COUNT(*) AS count,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

SELECT f.fund_house,
       ROUND(AVG(n.nav), 2) AS avg_nav
FROM fact_nav n
JOIN dim_fund f ON n.amfi_code = f.amfi_code
GROUP BY f.fund_house
ORDER BY avg_nav DESC;

SELECT scheme_name, fund_house, sharpe_ratio, risk_grade
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 5;

SELECT kyc_status,
       COUNT(*) AS count,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM fact_transactions), 2) AS percentage
FROM fact_transactions
GROUP BY kyc_status;