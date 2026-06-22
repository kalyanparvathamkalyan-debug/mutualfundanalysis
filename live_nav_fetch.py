import pandas as pd
import requests
#fund schemas list with their codes
schemes={
    'HDFC_Top100':125497,
    'SBI_Bluechip':119551,
    'ICICI_Bluechip':120503,
    'Nippon_LargeCap':118632,
    'Axis_Bluechip':119092,
    'Kotak_bluechip':120841
}
#fetching nav data for each scheme
for name,code in schemes.items():
    url=f'https://api.mfapi.in/mf/{code}'
    response=requests.get(url)
    
    if response.status_code==200:
        data=response.json()
        df=pd.DataFrame(data['data'])
        
        #saving to raw folder
        save_path=f'data/raw/{name}_nav.csv'
        df.to_csv(save_path,index=False)
        print(f'saved:{name}-{len(df)}records')
    else:
        print(f'Faild:{name}')