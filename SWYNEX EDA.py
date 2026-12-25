#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd, matplotlib.pyplot as plt
base = r"C:\Users\David\SWYNEX-Data-Cleaning-Preparation"
df = pd.read_csv(base + r"\cleaned\online_retail_clean.csv",
                 parse_dates=["InvoiceDate"],
                 dtype={"InvoiceNo": str, "StockCode": str, "CustomerID": str})
df["Month"]   = df["InvoiceDate"].dt.to_period("M").astype(str)
df["Hour"]    = df["InvoiceDate"].dt.hour
df["Weekday"] = df["InvoiceDate"].dt.day_name()
print(df.shape)
df[["Quantity", "UnitPrice", "TotalPrice"]].describe()


# In[3]:


df = df.drop(columns=["IsCancelled"], errors="ignore")   # leftover column from Task 1

cols = ["InvoiceNo","Description","Quantity","UnitPrice","TotalPrice","InvoiceDate"]
print(df.nlargest(5, "TotalPrice")[cols])
print("Prices under 0.01:", (df["UnitPrice"] < 0.01).sum())

# working copy without the extreme orders, used for all charts
df_eda = df[df["Quantity"] < 10000].copy()
print(len(df) - len(df_eda), "extreme rows set aside")


# In[4]:


df.groupby("Month")["TotalPrice"].sum().plot(kind="line", marker="o", title="Monthly revenue"); plt.show()
df.groupby("Country")["TotalPrice"].sum().nlargest(10).plot(kind="barh", title="Top 10 countries by revenue"); plt.show()
df.groupby("Description")["Quantity"].sum().nlargest(10).plot(kind="barh", title="Top 10 products by units"); plt.show()
df.groupby("Hour")["TotalPrice"].sum().plot(kind="bar", title="Revenue by hour"); plt.show()
df.groupby("Weekday")["TotalPrice"].sum().plot(kind="bar", title="Revenue by weekday"); plt.show()
df.groupby("InvoiceNo")["TotalPrice"].sum().plot(kind="box", vert=False, title="Order value (anomalies)"); plt.show()


# In[5]:


df_eda.groupby("Month")["TotalPrice"].sum().plot(kind="line", marker="o", title="Monthly revenue"); plt.show()
df_eda.groupby("Description")["Quantity"].sum().nlargest(10).plot(kind="barh", title="Top 10 products by units"); plt.show()
df_eda.groupby("InvoiceNo")["TotalPrice"].sum().plot(kind="box", vert=False, title="Order value (log scale)"); plt.xscale("log"); plt.show()


# In[6]:


orders = df_eda.groupby("InvoiceNo")["TotalPrice"].sum()
print("Avg order:", round(orders.mean(),2), "| Median:", round(orders.median(),2))

cust = (df_eda[df_eda["CustomerID"]!="UNKNOWN"]
        .groupby("CustomerID")["TotalPrice"].sum().sort_values(ascending=False))
print("Top 10% customers' share of revenue:", round(cust.head(int(len(cust)*0.1)).sum()/cust.sum()*100,1), "%")

tot = df_eda["TotalPrice"].sum()
print("UK share:", round(df_eda[df_eda["Country"]=="United Kingdom"]["TotalPrice"].sum()/tot*100,1), "%")
print("Guest share:", round(df_eda[df_eda["CustomerID"]=="UNKNOWN"]["TotalPrice"].sum()/tot*100,1), "%")
print("Last sale date:", df_eda["InvoiceDate"].max())

canc = pd.read_csv(base + r"\cleaned\online_retail_cancellations.csv")
print(canc[canc["Quantity"].abs().isin([80995, 74215])][["InvoiceNo","Quantity","InvoiceDate"]])


# In[7]:


df_eda.sample(100000, random_state=1).to_csv(base + r"\cleaned\online_retail_clean_sample_100k.csv", index=False)


# In[8]:


import os
p = base + r"\cleaned\online_retail_clean_sample_100k.csv"
print(round(os.path.getsize(p)/1e6, 1), "MB")


# ## Key Insights
# 
# 1. **Strong seasonality:** monthly revenue sits around £0.5–0.7M through spring and summer, then climbs from September and peaks in November at about £1.4M, roughly double the spring level. The December drop is a partial month, because the data ends on 9 Dec 2011.
# 2. **UK dependence:** the United Kingdom generates 84.7% of revenue. The next markets (Netherlands, EIRE, Germany, France) are far smaller, which is a concentration risk.
# 3. **Customer concentration:** among identified customers, the top 10% generate 60.4% of revenue. A further 15.1% of revenue comes from guest checkouts with no customer ID, which limits customer-level analysis.
# 4. **Skewed order values:** the average order is £506.19 but the median is only £302.32. The log-scale box plot shows a long tail of very large, probably wholesale, orders.
# 5. **Trading pattern:** most revenue is made between 10:00 and 15:00. Thursday is the strongest day (about £2M) and Sunday the weakest, and there are no Saturday sales in the data.
# 6. **Anomaly found:** two orders of 74,215 and 80,995 units (about £245,653 combined) were cancelled within minutes (invoices C541433 and C581484). Without removing them, revenue would be overstated, so they were set aside for the charts.
