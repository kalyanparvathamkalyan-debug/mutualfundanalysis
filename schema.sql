--sqllite star schema
-- write CREATE TABLE statements for dim_fund
CREATE TABLE IF NOT EXISTS dim_fund(
    amfi_code TEXT PRIMARY KEY,
    fund-house TEXT NOT NULL,
    schema_name TEXT NOT NULL,
    category TEXT,
    sub_category TEXT,
    plan TEXT,
    benchmark TEXT,
    expense_ratio_pct REAL,
    exit_load_pct REAL,
    fund_manager TEXT,
    risk_category TEXT
);

-- dim_date
CREATE TABLE IF NOT EXISTS dim_date(
    date_id TEXT PRIMARY KEY,
    year INTEGER,
    month INTEGER,
    quarter INTEGER,
    month_name TEXT,
    is_weekday INTEGER
);
--fact_nav
CREATE TABLE IF NOT EXISTS fact_nav(
    id INT PRIMARY KEY AUTOINCREMENT,
    amfi_code TEXT NOT NULL,
    nav_date TEXT NOT NULL,
    nav REAL NOT NULL,
    daily_return_pct REAL,
    FOREIGN KEY(amfi_code) REFERNCES dim_fund(amfi_code)
);
--fact_transactions
CREATE TABLE IF NOT EXISTS fact_transaction(
    tx_id TEXT PRIMARY KEY,
    investor_id TEXT,
    amfi_code TEXT,
    transaction_date TEXT,
    transaction_type TEXT,
    amount_inr REAL,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    key_status TEXT,
    FOREIGN KEY(amfi_code) REFERENCES dim_fund(amfi_code)
);

 --fact_performance
 CREATE TABLE IF NOT EXISTS fact_performance(
    amfi_code TEXT PRIMARY KEY,
    return_1yr_pct REAL,
    return_3yr_pct REAL,
    return_5yr_pct REAL,
    sharpe_ratio REAL,
    alpha REAL,
    beta REAL,
    max_downdown_pct REAL,
    std_dev_ann_pct REAL,
    FOREIGN KEY(amfi_code)REFERENCES dim_fund(amfi_code)
 );
--fact_aum
CREATE TABLE IF NOT EXISTS fact_aum(
    id INT PRIMARY KEY AUTOINCREMENT,
    fund_house TEXT,
    quater TEXT,
    aum_crore REAL
);

