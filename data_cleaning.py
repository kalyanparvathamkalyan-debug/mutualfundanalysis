#task1
#importing  librarys
import pandas as pd
import numpy as np
print("cleaning data")

#cleaning nav_history.csv file
print("\n cleaning nav_history")
#loading files and with limit
df_nav=pd.read_csv("data/raw/02_nav_history.csv")
print(f'Original shape:{df_nav.shape}')
print(df_nav.head(10))

#parse dates to datetime
df_nav['date'] =pd.to_datetime(df_nav['date'])

#sort by amfi_code + date
df_nav=df_nav.sort_values(['amfi_code','date']).reset_index(drop=True)
# forward-fill missing NAV for holidays/weekends
df_nav['nav']=df_nav.groupby('amfi_code')['nav'].ffill
#remove duplicates
before=len(df_nav)
df_nav=df_nav.drop_duplicates()
print(f'Duplicates remove:{before-len(df_nav)}')
#validate NAV > 0
df_nav['nav']=pd.to_numeric(df_nav['nav'],errors='coerce')
df_nav=df_nav.dropna(subset=['nav'])
df_nav = df_nav[df_nav['nav']>0]
#checking nulls
print(f'nulls after cleaning:{df_nav.isnull().sum().sum()}')
print(f'final shape:{df_nav.shape}')
#saving files
df_nav.to_csv('data/processed/clean_nav.csv',index=False)
print("saved:data/processed/clean_nav.csv")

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

"""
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
"""