import pandas as pd
import sqlite3

# Read CSV file
df = pd.read_csv("../sales_data.csv")

print("Original Data:")
print(df)

# Create total price column
df["total_price"] = df["quantity"] * df["price"]

print("\nAfter Adding Total Price:")
print(df)

# Create database connection
conn = sqlite3.connect("../sales.db")

# Store data into SQL table
df.to_sql("sales_table", conn, if_exists="replace", index=False)

print("\nData saved into database successfully!")

# SQL query
query = """
SELECT product, total_price
FROM sales_table
WHERE total_price > 2000
"""

result = pd.read_sql(query, conn)

print("\nProducts with sales greater than 2000:")
print(result)

# Close connection
conn.close()
import matplotlib.pyplot as plt

# Create chart
plt.bar(df["product"], df["total_price"])

# Chart title
plt.title("Product Sales")

# Labels
plt.xlabel("Product")
plt.ylabel("Total Price")

# Show chart
plt.show()
