#task1
#importing  librarys
import pandas as pd
import numpy as np

# Task 1: Clean NAV History
print("\n--- Cleaning NAV History ---")

# Load
df_nav = pd.read_csv('data/raw/02_nav_history.csv')
print(f"Original shape: {df_nav.shape}")
print(df_nav.head(3))

# Column names check
print(f"Columns: {df_nav.columns.tolist()}")

# NAV column exact name telusuko
print(f"Data types before: {df_nav.dtypes}")

# Date convert
df_nav['date'] = pd.to_datetime(df_nav['date'], errors='coerce')

# NAV column ni numeric ga convert — STRING aithe idi fix chestundi
df_nav['nav'] = pd.to_numeric(df_nav['nav'], errors='coerce')

print(f"Data types after: {df_nav.dtypes}")
print(f"Null count after conversion: {df_nav.isnull().sum()}")

# Sort
df_nav = df_nav.sort_values(
    ['amfi_code', 'date']
).reset_index(drop=True)

# Forward fill
df_nav['nav'] = df_nav.groupby('amfi_code')['nav'].ffill()

# Duplicates remove
before = len(df_nav)
df_nav = df_nav.drop_duplicates()
print(f"Duplicates removed: {before - len(df_nav)}")

# NAV > 0 validate
before2 = len(df_nav)
df_nav = df_nav[df_nav['nav'] > 0]
print(f"Invalid NAV rows removed: {before2 - len(df_nav)}")

# Null rows drop
df_nav = df_nav.dropna(subset=['nav', 'date'])

print(f"Nulls after cleaning: {df_nav.isnull().sum().sum()}")
print(f"Final shape: {df_nav.shape}")
print(f"Sample data:")
print(df_nav.head(5))

# Save
df_nav.to_csv('data/processed/clean_nav.csv', index=False)
print("Saved: data/processed/clean_nav.csv")

# Verify saved file
verify = pd.read_csv('data/processed/clean_nav.csv')
print(f"\nVerification — clean_nav.csv shape: {verify.shape}")
print(verify.head(3))

#task 2
print('\n ----cleaning transitions----')
df_tx=pd.read_csv('data/raw/08_investor_transactions.csv')
print(f'Original shape:{df_tx.shape}')
# fix date formats
df_tx['transaction_date']=pd.to_datetime(df_tx['transaction_date'])
#standardise transaction_type values (SIP/Lumpsum/Redemption)
df_tx['transaction_type']=df_tx['transaction_type'].str.strip().str.upper()
print("transaction type")
print(df_tx['transaction_type'].value_counts())

#validate amount > 0
before=len(df_tx)
df_tx=df_tx[df_tx['amount_inr']>0]
print(f'invalid amount rows removed:{before-len(df_tx)}')

#check KYC status enum values
print("kyc status values")
print(df_tx['kyc_status'].value_counts())
#remove duplicate
df_tx=df_tx.drop_duplicates()
print(f'finalshapes:{df_tx.shape}')
df_tx.to_csv('data/processed/clean_transaction.csv',index=False)
print("saved:data/processed/clean_trasaction.csv")

#task3
#clean schema performance
print("----clean schema performance----")
df_perf=pd.read_csv('data/raw/07_scheme_performance.csv')
print(f'Original shape:{df_perf.shape}')
print(df_perf.columns.tolist())
#validate all return values are numeric
return_cols=['return_1yr_pct','return_3yr_pct','return_5yr_pct','sharp_ration','alpha','beta']
existing_cols=[col for col in return_cols if col in df_perf.columns]
print("nulls per column")
print(df_perf[existing_cols].isnull().sum())

for col in existing_cols:
    df_perf[col]=pd.to_numeric(df_perf[col],errors='coerce')

if 'expense_ration_pct' in df_perf.columns:
    invalid_expense=df_perf[
    (df_perf['expense_ratio_pct']<0.1)|
    (df_perf['expense_ratio_pct']>2.5)
    ]
    #flag anomalies
    print(f'anomalous expense ratio records:{len(invalid_expense)}')
if'sharpe_ratio' in df_perf.columns:
    df_perf['sharpe_flag']=df_perf['sharpe_ratio']<0
    print(f'negative sharp funds:{df_perf['sharpe_flag'].sum()}')
    df_perf.to_csv('data/processed/clean_performance.csv',index=False)
    print("saved:data/processed/clean_performance.csv")


#task 4
print("\n---clean remaining files---")
files_to_clean={
    '01_fund_master.csv':'clean_fund_master.csv',
    '03_aum_by_fund_house.csv':'clean_aum_by_fund_house.csv',
    '04_monthly_sip_inflows.csv':'clean_monthly_sip_inflows.csv',
    '05_category_inflows.csv':'clean_category_inflows.csv',
    '06_industry_folio_count.csv':'clean_industry_folio_count.csv',
    '09_portfolio_holdings.csv':'clean_portfolio_holdings.csv',
    '10_benchmark_indices.csv':'clean_benchmark_indices.csv'
}
for raw_file,clean_file in files_to_clean.items():
    print(f'\n cleaning:{raw_file}')
    df=pd.read_csv(f'data/raw/{raw_file}')
    print(f'original shape:{df.shape}')
    #cheking nulls
    print(f'nulls:{df.isnull().sum().sum()}')
    #removing duplicates
    df=df.drop_duplicates()
    for col in df.columns:
        if'date' in col.lower() or 'month' in col.lower():
            try:
                df[col]=pd.to_datetime(df[col])
            except:
                pass
    df.to_csv(f'data/processed/{clean_file}',index=False)
    print(f'saved:{clean_file}-{df.shape}')
print('\n all 10 files cleaned')
print(df_nav.dtypes)
