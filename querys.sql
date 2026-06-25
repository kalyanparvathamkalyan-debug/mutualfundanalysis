---10 sql querys


---query 1 top 5 funds by aum
SELECT f.scheme_name,f.fund_house,a.aum_crore FROM dim_fundsf
JOIN fact_aum a ON f.fund_house = a.fund_house
ORDER BY a.aum_crore DESC
LIMIT 5;

---query 2 average nav per month per fund
SELECT amfi_code,strftime('%y-%m',nav_date) as month,ROUND(AVG(nav),2) as avg_nav
FROM fact_nav
GROUP BY amfi_code,month
ORDER BY amfi_code,month;

---query3 funds with expense ration less than 1%
SELECT scheme_name,fund_house,category,expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct<10
ORDER BY expense_ratio_pct ASC;

---query 4 transaction by state
SELECT state,COUNT(*) as total_transaction,SUM(amount_inr) as total_amount,
ROUND(AVG(amonut_inr),2) as avg_amount
FROM fact_transactions
WHERE transaction_type='SIP'
GROUP BY state
ORDER BY total_amount DESC

---query5 top 5 funds by shape ratio
SELECT f.scheme_name,f.category,p.sharpe_ratio,p.return_3yr_pct,p.alpha
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code=f.amfi_code
ORDER BY p.sharpe_ratio DESC
LIMIT 5;

---query6 category wise fund count and avg expense
SELECT category,count(*) as fund_count,ROUND(AVG(expense_ratio_pct),2) as avg_expense
FROM dim_fund
GROUP BY category
ORDER BY fund_count DESC;

--QUERY7 highest nav ever recorded per fund
SELECT f.scheme_name,MAX(n.nav) as highest_nav
MIN(n.nav) as lowest_nav,
ROUND(MAX(n.nav)-MIN(n.nav),2) as nav_range
FROM fact_nav n
JOIN dim_fundf ON n.amfi_code=f.amfi_code
GROUP BY n.amfi_code
ORDER BY highest_nav DESC;

---query8 gender wise investment analysis
SELECT gender,COUNT(*) as investors,SUM(amount_inr) as total_invested,
ROUND(AVG(amount_inr),2) as avg_investment
FROM fact_transections
GROUP BY gender;

----query9 top performance funds -1yr return
SELECT f.scheme_name,f.fund_house,p.return_1yr_pct,p.return_3yr_pct,p.max_drawdown_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code=f.amfi_code
ORDER BY p.return_1yr_pct DESC
LIMIT 10;

---QUERY 10 age group wise  sip analysis
SELECT age_group,COUNT(*) as sip_count
SUM(amount_inr) as total_sip
ROUND(AVG(amount_inr),2) as avg_sip
FROM fact_transections
WhERE transection_type='sip'
GROUP BY age_group
ORDER BY total_sip DESC;


