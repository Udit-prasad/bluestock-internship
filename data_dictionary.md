# Data Dictionary — Bluestock Fintech Mutual Fund Analytics

## 01_fund_master.csv

| Column | Type | Description |
|--------|------|-------------|
| amfi_code | int | Unique AMFI scheme code assigned to each mutual fund plan |
| scheme_name | string | Full name of the mutual fund scheme including plan and option |
| fund_house | string | Name of the Asset Management Company |
| category | string | Broad category — Equity or Debt |
| sub_category | string | Specific fund type — Large Cap, Small Cap, ELSS etc |
| plan | string | Regular or Direct plan |
| launch_date | string | Date the scheme was launched |
| benchmark | string | Index used to benchmark fund performance |
| expense_ratio_pct | float | Annual fee charged by the fund as percentage of AUM |
| exit_load_pct | float | Fee charged on redemption before lock-in period |
| min_sip_amount | int | Minimum monthly SIP investment in INR |
| min_lumpsum_amount | int | Minimum one-time investment in INR |
| fund_manager | string | Name of the fund manager |
| risk_category | string | Risk level — Low, Moderate, High etc |
| sebi_category_code | string | SEBI assigned category code |

## 02_nav_history.csv

| Column | Type | Description |
|--------|------|-------------|
| amfi_code | int | Foreign key linking to fund master |
| date | datetime | Trading date of the NAV value |
| nav | float | Net Asset Value per unit in INR on that date |

## 03_aum_by_fund_house.csv

| Column | Type | Description |
|--------|------|-------------|
| date | string | Month-end date of AUM snapshot |
| fund_house | string | Name of the Asset Management Company |
| aum_lakh_crore | float | Total AUM in lakh crore INR |
| aum_crore | int | Total AUM in crore INR |
| num_schemes | int | Number of active schemes under this fund house |

## 04_monthly_sip_inflows.csv

| Column | Type | Description |
|--------|------|-------------|
| month | string | Month in YYYY-MM format |
| sip_inflow_crore | int | Total SIP inflows for the month in crore INR |
| active_sip_accounts_crore | float | Number of active SIP accounts in crore |
| new_sip_accounts_lakh | float | New SIP accounts opened in lakh |
| sip_aum_lakh_crore | float | Total SIP AUM in lakh crore INR |
| yoy_growth_pct | float | Year on year growth percentage — null for first 12 months |

## 05_category_inflows.csv

| Column | Type | Description |
|--------|------|-------------|
| month | string | Month in YYYY-MM format |
| category | string | Fund category — Large Cap, Mid Cap etc |
| net_inflow_crore | float | Net inflow into the category in crore INR |

## 06_industry_folio_count.csv

| Column | Type | Description |
|--------|------|-------------|
| month | string | Month in YYYY-MM format |
| total_folios_crore | float | Total investor folios across industry in crore |
| equity_folios_crore | float | Equity fund folios in crore |
| debt_folios_crore | float | Debt fund folios in crore |
| hybrid_folios_crore | float | Hybrid fund folios in crore |
| others_folios_crore | float | Other category folios in crore |

## 07_scheme_performance.csv

| Column | Type | Description |
|--------|------|-------------|
| amfi_code | int | Unique AMFI scheme code |
| scheme_name | string | Full scheme name |
| fund_house | string | Asset Management Company name |
| category | string | Fund category |
| plan | string | Regular or Direct |
| return_1yr_pct | float | Annualised return over 1 year in percentage |
| return_3yr_pct | float | Annualised return over 3 years in percentage |
| return_5yr_pct | float | Annualised return over 5 years in percentage |
| benchmark_3yr_pct | float | Benchmark index 3 year return for comparison |
| alpha | float | Excess return over benchmark — higher is better |
| beta | float | Fund sensitivity to market movements |
| sharpe_ratio | float | Risk adjusted return — higher means better return per unit risk |
| sortino_ratio | float | Downside risk adjusted return |
| std_dev_ann_pct | float | Annualised standard deviation of returns |
| max_drawdown_pct | float | Maximum peak to trough decline in percentage |
| aum_crore | int | Assets under management in crore INR |
| expense_ratio_pct | float | Annual fund management fee as percentage |
| morningstar_rating | int | Morningstar star rating from 1 to 5 |
| risk_grade | string | Risk classification — Low to Very High |

## 08_investor_transactions.csv

| Column | Type | Description |
|--------|------|-------------|
| investor_id | string | Unique investor identifier |
| transaction_date | datetime | Date of the transaction |
| amfi_code | int | Fund scheme code |
| transaction_type | string | Type — SIP, Lumpsum, or Redemption |
| amount_inr | int | Transaction amount in INR |
| state | string | Investor state |
| city | string | Investor city |
| city_tier | string | City tier — T30 or B30 |
| age_group | string | Investor age bracket |
| gender | string | Investor gender |
| annual_income_lakh | float | Annual income in lakh INR |
| payment_mode | string | UPI, Cheque, Mandate, Net Banking |
| kyc_status | string | KYC verification status — Verified or Pending |

## 09_portfolio_holdings.csv

| Column | Type | Description |
|--------|------|-------------|
| amfi_code | int | Fund scheme code |
| stock_symbol | string | NSE stock ticker symbol |
| stock_name | string | Full company name |
| sector | string | Industry sector of the stock |
| weight_pct | float | Percentage weight of stock in the fund portfolio |
| market_value_cr | float | Market value of holding in crore INR |
| current_price_inr | float | Current stock price in INR |
| portfolio_date | string | Date of portfolio snapshot |

## 10_benchmark_indices.csv

| Column | Type | Description |
|--------|------|-------------|
| date | string | Trading date |
| index_name | string | Name of the benchmark index — NIFTY50 etc |
| close_value | float | Closing value of the index on that date |