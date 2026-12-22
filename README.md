# Cleaned-Messy-Spreadsheet
Learned Pandas and how to clean and organize a spreadsheet

I used pandas for the first time.
The code has comments that points out the exact steps on how i cleaned it.
I also went ahead and got the total sales for each product and month in separate sheets.
I changed every date format to year-month-day and then year-month for total_month_sales because they were all random and scrambled in different formats.
Dates with dashes and the year last were read as day-month-year, because that's how this file is formatted.
Order 1011 had Qty -3 but a Total of 5400, so in turn i recalculated Qty by dividing total by Unit Price which returned 6. This shall fix all values in qty that are in the negatives.
and deleted duplicate rows.

From one heck of a messy fake sales example spreadsheet
<img width="336" height="723" alt="image" src="https://github.com/user-attachments/assets/d50f963c-506b-4dba-8266-726f9a0ed143" />

Into a nice looking, fantastic, organized and eye candy one.
<img width="375" height="673" alt="image" src="https://github.com/user-attachments/assets/4fa375a5-7b38-45cb-aecb-7d3e0991764b" />


I recalculated the missing and negative Total/Qty Values, fixed their data types, And decided that with missing names it is just better to label them as "Unknown".
sorted out the order of rows by date and Order ID from oldest to newest and so orders on the same day always come out in the same order.
And one last thing. The script checks for any mismatched rows of Total and confirms if Total = Qty x Unit Price then stops from exporting if there are any mismatches
Heads up: the script assumes whole-number prices, and its check can't catch errors in rows where Qty was recalculated from Total
If you would like to test this out yourself you oughtta run in your terminal
```
pip install pandas openpyxl 
```
and
```
python Pandas.py 
```
