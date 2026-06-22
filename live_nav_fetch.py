import requests
import pandas as pd

def fetch_nav(scheme_code, scheme_name):
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    response = requests.get(url)
    data = response.json()
    
    meta = data['meta']
    nav_records = data['data']
    
    df = pd.DataFrame(nav_records)
    df['scheme_code'] = scheme_code
    df['scheme_name'] = scheme_name
    
    print(f"Fetched: {scheme_name} — {len(df)} records")
    print(f"Latest NAV: {df['date'].iloc[0]} = {df['nav'].iloc[0]}")
    print(f"Meta: {meta}\n")
    
    return df

# Task 4 — HDFC Top 100 Direct (scheme code 125497)
hdfc_df = fetch_nav(125497, "HDFC Top 100 Direct")
hdfc_df.to_csv('data/raw/nav_hdfc_top100.csv', index=False)

# Task 5 — 5 Key Bluechip Schemes
schemes = {
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}

all_dfs = []
for code, name in schemes.items():
    df = fetch_nav(code, name)
    all_dfs.append(df)

combined = pd.concat(all_dfs, ignore_index=True)
combined.to_csv('data/raw/nav_5_bluechip_funds.csv', index=False)

print("All NAV data saved to data/raw/")