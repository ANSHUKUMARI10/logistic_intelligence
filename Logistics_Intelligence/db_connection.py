import mysql.connector
from dotenv import load_dotenv
import os

# Load credentials from .env file
load_dotenv()

# Connect to MySQL database
connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

print("Successfully connected to MySQL!")
print("Database:", connection.database)


import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

# Retrieve total number of vehicles
cursor.execute("SELECT COUNT(*) FROM vehicles")

result = cursor.fetchone()

print("Total vehicles:", result[0])

cursor.close()


import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

# Check 1: Count total vehicles
cursor.execute("SELECT COUNT(*) FROM vehicles")
python_count = cursor.fetchone()[0]

print("Total vehicles:", python_count)


# Check 2: Retrieve five sample records
cursor.execute("SELECT * FROM vehicles LIMIT 5")
records = cursor.fetchall()

print("\nSample vehicle records:")
for record in records:
    print(record)


cursor.close()



import mysql.connector
import pandas as pd
from dotenv import load_dotenv
import os

# Load database credentials
load_dotenv()

# Connect to MySQL
connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

print("Successfully connected to MySQL!")

# Retrieve vehicle data from MySQL
query = "SELECT * FROM vehicles"

# Store data in Pandas DataFrame
df = pd.read_sql(query, connection)

# Display first 5 rows
print("\nFirst 5 vehicle records:")
print(df.head())

# Display total rows and columns
print("\nDataFrame shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns)

# Filter operational vehicles
operational_vehicles = df[df["status"] == "Operational"]

print("\nOperational Vehicles:")
print(operational_vehicles)

print("\nTotal operational vehicles:", len(operational_vehicles))

transport_vehicles = df[df["vehicle_type"] == "Transport Vehicle"]

print("\nTransport vehicles are:")
print(transport_vehicles)

print("\nTotal number of transport vehicles:", len(transport_vehicles))

# Close connection

print("Total records loaded:", len(df))
print(df["vehicle_type"].unique())

# Sort vehicles by mileage (highest to lowest)

sorted_vehicles = df.sort_values(
    by="mileage",
    ascending=False
)

print("\nVehicles sorted by mileage:")
print(
    sorted_vehicles[
        ["vehicle_id", "vehicle_type", "acquisition_date", "mileage"]
    ].head(10).to_string(index=False)
)
# Count vehicles in each category

vehicle_count = df.groupby("vehicle_type").size()

print("\nVehicle count by category:")
print(vehicle_count)
# Calculate average mileage by vehicle category

average_mileage = df.groupby("vehicle_type")["mileage"].mean()

print("\nAverage mileage by vehicle category:")
print(average_mileage.head())

# Calculate average mileage by vehicle category
average_mileage = df.groupby("vehicle_type")["mileage"].mean()

# Sort average mileage in descending order
sorting_group = average_mileage.sort_values(ascending=False)

print("\nAverage mileage by vehicle category:")
print(sorting_group)
# Multiple statistics for each vehicle category

vehicle_analysis = df.groupby("vehicle_type")["mileage"].agg(
    ["count", "mean", "max", "min"]
)

print("\nVehicle Category Analysis:")
print(vehicle_analysis)

import pandas as pd
from db_connection import connection

# 1. Connect to MySQL

print("Successfully connected to MySQL!")

# 2. Load both tables into DataFrames
vehicles_df = pd.read_sql("SELECT * FROM vehicles", connection)
units_df = pd.read_sql("SELECT * FROM units", connection)

# 3. Close the database connection


# 4. Merge both DataFrames using unit_id
merged_data = pd.merge(
    vehicles_df,
    units_df,
    on="unit_id",
    how="inner"
)

# 5. Display the results
print("\nFirst 5 Vehicles:")
print(vehicles_df.head())

print("\nFirst 5 Units:")
print(units_df.head())

print("\nMerged Data:")

print(
    merged_data[["vehicle_id", "unit_id", "vehicle_type"]]
    .head(20)
    .to_string(index=False)
)

# 6. Display merged DataFrame information
print("\nMerged Data Shape:")
print(merged_data.shape)

print("\nMerged Data Columns:")
print(merged_data.columns.tolist())

# 7. Count vehicles by unit
vehicle_count = merged_data.groupby("unit_id").size()

print("\nVehicle Count by Unit:")
print(vehicle_count)

# Check missing values
print("\nMissing Values:")
print(merged_data.isnull().sum())
# Check duplicate records
print("\nDuplicate Records:")
print(merged_data.duplicated().sum())

df["mileage_category"] = df["mileage"].apply(
    lambda x: "High Mileage" if x > 100000 else "Normal Mileage"
)
print(df["mileage_category"].head())


# Create mileage category in merged DataFrame

merged_data["mileage_category"] = merged_data["mileage"].apply(
    lambda x: "High Mileage" if x > 100000 else "Normal Mileage"
)

# Display selected columns

print("\nMerged Data with Mileage Category:")
print(
    merged_data[
        ["unit_id", "vehicle_id", "mileage", "mileage_category"]
    ].head().to_string(index=False))
    # Replace values in status column

df["status"] = df["status"].replace({
    "Operational": "Active",
    "Under Maintenance": "Maintenance",
    "Inactive": "Not Active"
})

print(df["status"].value_counts())
status_count = df["status"].value_counts()

status_count = df["status"].value_counts()

print(status_count.sort_values(ascending=True))

