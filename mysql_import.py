
import mysql.connector
import pandas as pd

# MYSQL CONNECTION
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bomathi@2007",
    database="customer_segmentation_db"
)

cursor = conn.cursor()

print("MySQL Connected Successfully!")

# LOAD CSV FILES
retail = pd.read_csv("data/cleaned_online_retail.csv")
rfm = pd.read_csv("data/rfm_customer_data.csv")
segments = pd.read_csv("data/final_customer_segments.csv")

# CREATE TABLES
cursor.execute("""
CREATE TABLE IF NOT EXISTS retail_transactions (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(30),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(12,2),
    CustomerID INT,
    Country VARCHAR(100),
    TotalAmount DECIMAL(12,2)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_rfm (
    CustomerID INT PRIMARY KEY,
    Recency INT,
    Frequency INT,
    Monetary DECIMAL(15,2)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_segments (
    CustomerID INT PRIMARY KEY,
    Recency INT,
    Frequency INT,
    Monetary DECIMAL(15,2),
    Cluster INT,
    Segment VARCHAR(100)
)
""")

# IMPORT RETAIL DATA
cursor.execute("DELETE FROM retail_transactions")

retail = retail.where(pd.notna(retail), None)

retail_query = """
INSERT INTO retail_transactions
(InvoiceNo, StockCode, Description, Quantity, InvoiceDate,
 UnitPrice, CustomerID, Country, TotalAmount)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

retail_data = [
    tuple(row)
    for row in retail.itertuples(index=False, name=None)
]

cursor.executemany(retail_query, retail_data)

# IMPORT RFM DATA
cursor.execute("DELETE FROM customer_rfm")

rfm_data = [
    tuple(row)
    for row in rfm.itertuples(index=False, name=None)
]

cursor.executemany("""
INSERT INTO customer_rfm
(CustomerID, Recency, Frequency, Monetary)
VALUES (%s,%s,%s,%s)
""", rfm_data)

# IMPORT SEGMENT DATA
cursor.execute("DELETE FROM customer_segments")

segment_data = [
    tuple(row)
    for row in segments.itertuples(index=False, name=None)
]

cursor.executemany("""
INSERT INTO customer_segments
(CustomerID, Recency, Frequency, Monetary, Cluster, Segment)
VALUES (%s,%s,%s,%s,%s,%s)
""", segment_data)

# SAVE CHANGES
conn.commit()

print("\nDATA IMPORT COMPLETED!")
print("Retail Transactions:", len(retail_data))
print("RFM Customers:", len(rfm_data))
print("Customer Segments:", len(segment_data))

cursor.close()
conn.close()

print("\nMySQL Connection Closed!")
