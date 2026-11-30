#Reflection questions
#
#1.Filling, I think this decision was the most difficult in
#filling missing quantities with the average. I would actually want to know the
#actual quantity sold before deciding to use the average. But I think it was the best
#cause I needed info for the missing quantity because it info that was important to have.
#
#2. I dont really know, I think my comments are pretty clear in what they do
#like what the line of code is for. But I don't think I really put a good reason or explanation
#on why I did it.
#
#3.Maaximum quantity sold being 9,999 which is a crazy amount. Also the negative
#prices and revenues that can be known for refunds. 

print("--Exercise 1--")
#Setting up panda + CSV file
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())
#Data quality issues:
#1. Order ID has 31 missing values. 
#2. Order date has 25 missing values.
#3. Region has 111 missing values. 
#4. Unit price is being stored as a string instead of a numeric data type.

print("--Exercise 2--")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

print("--Exercise 3--")
print("Shape before cleaning:", df.shape)

#This drops the rows missing order_id or order_date cause 
# these are important for identifying and tracking an order so orders
# without would be difficult to work with.
df = df.dropna(subset=["order_id", "order_date"])

#This fills the empty space of orders that are missing quanitity 
#with the average quantity sold so don't need to get rid of entire orders.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

#This displays the spreadsheet after missing order IDs
# and datesthat have been removed.
print("Shape after cleaning:", df.shape)

print("--Exercise 4--")
#This line helps convert dates that it doesn't understand into
#NaT, just means missing data.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Invalid dates:", df["order_date"].isna().sum())

#Removes dollar signs, removes commas and converts prices into decimal numbers.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

print(df["unit_price"].dtype)

#Turns quantities into whole numbers.
df["quantity_sold"] = df["quantity_sold"].astype(int)

#Multiples price of an item by the number sold to help calculate
#revenue for each order.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print("--Exercise 5--")
#This line below counts hw many duplicated rows are in the spreadsheet
print("Duplicates:", df.duplicated().sum())
#Removes those duplicates.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

print("--Exercise 6--")
print(df.describe().to_string())
#Statistics that look suspicious:
#1.Quantity sold - Maximum: 9,999 = Most of the orders
#have a median of 3 items. But one of the record has 9.999 
#items, this is not a realistic amount of a quantity so it could
#be a placeholder.
#2.Unit price - Minimum: -1,774.99 = its a negative price which is unusual,
#this could probably mean a refund happened or data entry error.
#3.Revenue - Maximum: 59,994 = Median for revenue is only 145.49
#so this maxium is unusually high and this is probably caused by the 
#suspicous quantity of 9,999.
df = df[df["quantity_sold"] != 9999]
print("Shape after removing placeholder quantities:", df.shape)

print("--Exercise 7--")
df.to_csv("data/clean_sales.csv", index=False)
#CHecs saved file.
df_check = pd.read_csv("data/clean_sales.csv")
print(df_check.info())
#This reorganizes the CSV from order_date column as dates instead of
#plain text.
df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df_check["order_date"].dtype)