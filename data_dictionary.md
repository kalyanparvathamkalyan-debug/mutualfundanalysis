# Data Dictionary — Bluestock MF Analytics

## 01_fund_master.csv / dim_fund
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| amfi_code | TEXT | AMFI unique scheme code | 119551 |
| fund_house | TEXT | AMC name | SBI Mutual Fund |
| scheme_name | TEXT | Full fund name | SBI Bluechip Direct Growth |
| category | TEXT | Equity/Debt/Hybrid | Equity |
| expense_ratio_pct | REAL | Annual fee % | 0.45 |
| risk_category | TEXT | SEBI risk level | High |

## 02_nav_history.csv / fact_nav
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| amfi_code | TEXT | Fund code (FK) | 119551 |
| date | DATE | NAV date | 2026-06-20 |
| nav | REAL | Net Asset Value Rs. | 892.45 |

## 03_aum_by_fund_house.csv / fact_aum
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| fund_house | TEXT | AMC name | SBI Mutual Fund |
| quarter | TEXT | Quarter period | 2025-Q4 |
| aum_crore | REAL | AUM in Rs. Crore | 125000 |

## 04_monthly_sip_inflows.csv
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| month | DATE | Month period | 2025-12 |
| sip_inflow_crore | REAL | SIP inflow Rs. Crore | 31002 |
| active_sip_accounts_crore | REAL | Active SIP accounts | 9.35 |

## 07_scheme_performance.csv / fact_performance
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| amfi_code | TEXT | Fund code (FK) | 119551 |
| return_1yr_pct | REAL | 1 year return % | 24.5 |
| return_3yr_pct | REAL | 3 year CAGR % | 18.2 |
| return_5yr_pct | REAL | 5 year CAGR % | 15.8 |
| sharpe_ratio | REAL | Risk adjusted return | 1.45 |
| alpha | REAL | Excess return vs benchmark | 2.3 |
| beta | REAL | Market sensitivity | 0.92 |
| max_drawdown_pct | REAL | Worst peak to trough % | -18.4 |

## 08_investor_transactions.csv / fact_transactions
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| investor_id | TEXT | Unique investor ID | INV000001 |
| transaction_date | DATE | Transaction date | 2026-06-20 |
| amfi_code | TEXT | Fund code (FK) | 119551 |
| transaction_type | TEXT | SIP/LUMPSUM/REDEMPTION | SIP |
| amount_inr | REAL | Amount in Rupees | 5000 |
| state | TEXT | Investor state | Telangana |
| city | TEXT | Investor city | Hyderabad |
| city_tier | TEXT | T30 or B30 city | T30 |
| age_group | TEXT | Age bracket | 26-35 |
| gender | TEXT | Male/Female | Male |
| kyc_status | TEXT | KYC verified or pending | Verified |

## 09_portfolio_holdings.csv
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| amfi_code | TEXT | Fund code | 119551 |
| stock_symbol | TEXT | Stock symbol | RELIANCE |
| weight_pct | REAL | Portfolio weight % | 8.5 |
| sector | TEXT | Industry sector | Energy |

## 10_benchmark_indices.csv
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| index_name | TEXT | Index name | Nifty 50 |
| date | DATE | Price date | 2026-06-20 |
| close | REAL | Closing value | 24500.75 |