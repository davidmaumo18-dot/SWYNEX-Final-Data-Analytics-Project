# SWYNEX Final Data Analytics Project: Online Retail Sales

## Problem statement
A UK online gift and homeware wholesaler wants to know where its sales come from, when they happen and which customers and products matter most, so it can plan stock, staffing and marketing.

## Dataset
- UCI Online Retail dataset: https://archive.ics.uci.edu/dataset/352/online+retail
- 541,909 sales lines, 1 Dec 2010 to 9 Dec 2011, mostly UK business customers
- Fields: invoice, product, quantity, date and time, price, customer and country

## Cleaning process
Full code: `01_cleaning/`

| Issue | What I did |
|---|---|
| Wrong data types | Customer, invoice and product codes converted to text |
| Blank product descriptions (about 1,455) | Removed: all had a price of 0 and no customer (stock adjustments) |
| Missing customer ID (135,080 lines) | Kept as real guest sales and flagged them |
| Duplicate lines (5,268) | Removed |
| Cancelled orders (9,251) | Moved to a separate file |
| Zero or negative quantities and prices | Removed |
| Postage, fees and manual entries | Removed |

Result: 541,909 rows became 522,712 clean rows, with no missing values and no duplicates.

## Analysis
Full code: `02_analysis/`
- Looked at sales by month, country, product, hour and weekday, and at order sizes
- Found two cancelled bulk orders (74,215 and 80,995 units, about £245,653) that would have overstated sales, and left them out

## Dashboard
Files: `03_dashboard/`
- Built in Power BI, with a web version (`index.html`) that works in any browser
- Summary cards: total sales (about £10.0M), 19,774 orders, average order £506, 4,333 customers
- Filters for country, month and weekday

## Key business insights
1. **Strong seasonality:** sales run at about £0.5-0.7M a month in spring and summer, then climb from September to about £1.4M in November.
2. **UK dependence:** the UK brings in 84.7% of sales.
3. **Customer concentration:** the top 10% of named customers bring in 60.4% of sales. 15.1% of sales come from guest checkouts with no customer ID.
4. **Order sizes:** the average order is £506, but the typical (median) order is £302, so a few very large orders pull the average up.
5. **Trading pattern:** most sales happen between 10:00 and 15:00. Thursday is the best day, Sunday the weakest, and there are no Saturday sales.
6. **Bulk-order trap:** two huge orders were cancelled within minutes and would have distorted every chart.

## Ideas worth exploring
- Plan stock and staff ahead of the September to November rush
- Test growth in other markets (Netherlands, Ireland, Germany, France) to reduce dependence on the UK
- Collect customer details at checkout, so more sales can be understood
- Look after the top customers with loyalty or wholesale offers
- Schedule promotions and support for 10:00 to 15:00 on weekdays

## Limitations
The data ends on 9 Dec 2011, so December looks low. The data folder holds a sample because the full file is too large for GitHub.

## Earlier tasks
- Task 1 (cleaning): https://github.com/davidmaumo18-dot/SWYNEX-Data-Cleaning-Preparation
- Task 2 (analysis): https://github.com/davidmaumo18-dot/SWYNEX-Exploratory-Data-Analysis
- Task 3 (dashboard): https://github.com/davidmaumo18-dot/SWYNEX-Interactive-Dashboard

Tools: Python (pandas, matplotlib), Jupyter, Power BI, HTML
