import pandas as pd
#Read CSV
df = pd.read_csv("messy_sales.csv")

#1. Strip spaces and non numbers, and standardizes capitalization for Product and Region
df["Product"] =  df["Product"].str.title()
df["Region"] = df["Region"].str.title()
df["Product"] = df["Product"].str.strip()
df["Region"] = df["Region"].str.strip()

#2. Calculates missing values for Qty and Total
 #Converts Total and Unit Price from string to floats and Qty from float to integer
df["Total"] = df["Total"].str.replace(r'\D+', '', regex=True)
df["Unit Price"] = df["Unit Price"].str.replace(r'\D+', '', regex=True)
df["Unit Price"] = df["Unit Price"].astype(float)
df["Total"] = df["Total"].astype(float)

 #Then gets nan values for Qty and Total and Calculates and returns the result
Total_Calculation = lambda: df['Unit Price'] * df['Qty']
df = df.fillna({"Total": Total_Calculation()})
Qty_Calculation  = lambda:df["Total"] / df["Unit Price"]
df = df.fillna({"Qty": Qty_Calculation()})

# 3. Fixes Head set
df["Product"] = df["Product"].replace({"Head set": "Headset", "Head Set": "Headset"})

# 4. Cleans Dates
df1 = pd.to_datetime(df["Date"], format="%d-%m-%Y",errors="coerce")
df2 = pd.to_datetime(df["Date"], format="%Y-%m-%d", errors="coerce")
df3 = pd.to_datetime(df["Date"], format="%m/%d/%Y", errors="coerce")
df4 = pd.to_datetime(df["Date"], format="%b %d, %Y", errors="coerce")

df["Date"] = df1.combine_first(df2).combine_first(df3).combine_first(df4)
# 5. Removes Duplicates
df = df.drop_duplicates()

# 7. Handles Negative Values
df.loc[df["Qty"] < 0, "Qty"] = df["Total"] / df["Unit Price"]

# 8. Calculates total sales by month and by product
total_product_sales = df.groupby("Product")
total_month_sales = df.groupby(pd.Grouper(key="Date", freq="ME"))

df_product_sales = total_product_sales["Total"].sum().reset_index()
df_monthly_sales = total_month_sales["Total"].sum().reset_index()

df["Date"] = df["Date"].dt.date
df_monthly_sales["Date"] = df_monthly_sales["Date"].dt.strftime("%Y-%m")

# 9. Handles Missing Names
df = df.fillna({"Sales Rep": "None"})

# 10. Sorts out the rows by Data
df = df.sort_values(by=["Date"])

# 11. Mismatch Check
Mismatched_row = df["Qty"] * df["Unit Price"] != df["Total"]
df.loc[df["Total"] == 0] = df["Qty"] * df["Unit Price"]
bad_rows = df[Mismatched_row]
if len(bad_rows) == 0:
      print("Check Passed: every Total is equal to Qty x Unit Price")
else:
      print("Error Mismatched Total")

# 12. Exports to Excel File along with the 2 summaries
with pd.ExcelWriter("messy_sales.xlsx") as writer:
      df.to_excel(writer, sheet_name="Clean Sales", index=False)
      df_product_sales.to_excel(writer, sheet_name="Sales Per Product", index=False)
      df_monthly_sales.to_excel(writer, sheet_name="Monthly Sales", index = False)

      for sheet in writer.sheets.values():
            for col in sheet.columns:
                  max_length =  max(len(str(cell.value or "")) for cell in col)
                  sheet.column_dimensions[col[0].column_letter].width = max_length + 3
