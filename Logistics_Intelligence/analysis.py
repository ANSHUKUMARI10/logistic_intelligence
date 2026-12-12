
# import pandas as pd
# from db_connection import connection

# # 1. Connect to MySQL

# print("Successfully connected to MySQL!")

# # 2. Load both tables into DataFrames
# vehicles_df = pd.read_sql("SELECT * FROM vehicles", connection)
# units_df = pd.read_sql("SELECT * FROM units", connection)
# df = pd.read_sql("SELECT * FROM vehicles", connection)



# # 3. Close the database connection


# # 4. Merge both DataFrames using unit_id
# merged_data = pd.merge(
#     vehicles_df,
#     units_df,
#     on="unit_id",
#     how="inner"
# )

# # 5. Display the results
# print("\nFirst 5 Vehicles:")
# print(vehicles_df.head())

# print("\nFirst 5 Units:")
# print(units_df.head())

# print("\nMerged Data:")
# print(merged_data.head().to_string(index=False))

# # 6. Display merged DataFrame information
# print("\nMerged Data Shape:")
# print(merged_data.shape)

# print("\nMerged Data Columns:")
# print(merged_data.columns.tolist())

# # 7. Count vehicles by unit
# vehicle_count = merged_data.groupby("unit_id").size()

# print("\nVehicle Count by Unit:")
# print(vehicle_count)

# # Create mileage category

# df["mileage_category"] = df["mileage"].apply(
#     lambda x: "High Mileage" if x > 100000 else "Normal Mileage"
# )

# # Display mileage category

# print("\nMileage Category:")
# print(df["mileage_category"].head())

# # Create mileage category in merged DataFrame

# merged_data["mileage_category"] = merged_data["mileage"].apply(
#     lambda x: "High Mileage" if x > 100000 else "Normal Mileage"
# )

# # Display selected columns

# print("\nMerged Data with Mileage Category:")
# print(
#     merged_data[
#         ["unit_id", "vehicle_id", "mileage", "mileage_category"]
#     ].head().to_string(index=False)

# )
# status_count = df["status"].value_counts()

# print(status_count.sort_values(ascending=True))
# df["mileage"] = df["mileage"].astype(float)
# print(df.dtypes)

# status_summary = df["status"].value_counts()

# print(status_summary.sort_values(ascending=False))


# # Load all 9 tables from MySQL




# locations_df = pd.read_sql("SELECT * FROM locations", connection)
# units_df = pd.read_sql("SELECT * FROM units", connection)
# vehicles_df = pd.read_sql("SELECT * FROM vehicles", connection)
# maintenance_df = pd.read_sql("SELECT * FROM maintenance_records", connection)
# equipment_df = pd.read_sql("SELECT * FROM equipment", connection)
# inventory_df = pd.read_sql("SELECT * FROM inventory_items", connection)
# transactions_df = pd.read_sql("SELECT * FROM inventory_transactions", connection)
# requests_df = pd.read_sql("SELECT * FROM supply_requests", connection)
# request_items_df = pd.read_sql("SELECT * FROM supply_request_items", connection)

# connection.close()

# print("All 9 tables loaded successfully!")


# # Display table names, shapes and columns

# tables = {
#     "Locations": locations_df,
#     "Units": units_df,
#     "Vehicles": vehicles_df,
#     "Maintenance": maintenance_df,
#     "Equipment": equipment_df,
#     "Inventory": inventory_df,
#     "Transactions": transactions_df,
#     "Supply Requests": requests_df,
#     "Request Items": request_items_df
# }

# for name, data in tables.items():
#     print(f"\n{name}")
#     print("Shape:", data.shape)
#     print("Columns:", data.columns.tolist())


# # import plotly to strat visulaization and graph 

# import pandas as pd
# import plotly.express as px


# # Count vehicles by status
# status_count = vehicles_df["status"].value_counts().reset_index()

# # Create a customised bar chart
# fig = px.bar(
#     status_count,
#     x="status",
#     y="count",
#     title="Vehicle Distribution by Status",
#     text="count",
#     color="status",
#     color_discrete_map={
#         "Operational": "#00C896",
#         "Under Maintenance": "#FFB547",
#         "Inactive": "#FF5C5C"
#     },
#     template="plotly_dark"
# )

# # Customise chart layout
# fig.update_layout(
#     title_x=0.5,
#     title_font_size=22,
#     xaxis_title="Vehicle Status",
#     yaxis_title="Number of Vehicles",
#     plot_bgcolor="#172033",
#     paper_bgcolor="#101827",
#     font=dict(
#         family="Arial",
#         size=13,
#         color="white"
#     ),
#     showlegend=False
# )

# # Display chart
# #fig.show()



# # Count vehicles by type
# type_count = vehicles_df["vehicle_type"].value_counts().reset_index()

# # Create bar chart
# fig = px.bar(
#     type_count,
#     x="vehicle_type",
#     y="count",
#     title="Vehicle Distribution by Type",
#     text="count",
#     color="vehicle_type",
#     color_discrete_sequence=["#263F73", "#20BFA9"],
#     template="plotly_dark"
# )

# # Customise chart appearance
# fig.update_layout(
#     title_x=0.5,
#     title_font_size=22,
#     xaxis_title="Vehicle Type",
#     yaxis_title="Number of Vehicles",
#     plot_bgcolor="#172033",
#     paper_bgcolor="#101827",
#     font=dict(
#         family="Arial",
#         size=13,
#         color="white"
#     ),
#     showlegend=False
# )

# # Display chart
# #fig.show()


# # Calculate average mileage for each vehicle type
# mileage_analysis = vehicles_df.groupby("vehicle_type")["mileage"].mean().reset_index()

# # Create bar chart
# fig = px.bar(
#     mileage_analysis,
#     x="vehicle_type",
#     y="mileage",
#     title="Average Mileage by Vehicle Type",
#     text_auto=".0f",
#     color="vehicle_type",
#     color_discrete_sequence=["#263F73", "#20BFA9"],
#     template="plotly_dark"
# )

# # Customise chart appearance
# fig.update_layout(
#     title_x=0.5,
#     title_font_size=22,
#     xaxis_title="Vehicle Type",
#     yaxis_title="Average Mileage",
#     plot_bgcolor="#172033",
#     paper_bgcolor="#101827",
#     font=dict(
#         family="Arial",
#         size=13,
#         color="white"
#     ),
#     showlegend=False
# )

# # Display chart
# #fig.show()


# # Count maintenance records by status
# maintenance_count = maintenance_df["status"].value_counts().reset_index()

# # Create interactive bar chart
# fig = px.bar(
#     maintenance_count,
#     x="status",
#     y="count",
#     title="Maintenance Records by Status",
#     text="count",
#     color="status",
#     color_discrete_sequence=["#263F73", "#20BFA9"],
#     template="plotly_dark"
# )

# # Customise chart appearance
# fig.update_layout(
#     title_x=0.5,
#     title_font_size=22,
#     xaxis_title="Maintenance Status",
#     yaxis_title="Number of Records",
#     plot_bgcolor="#172033",
#     paper_bgcolor="#101827",
#     font=dict(
#         family="Arial",
#         size=13,
#         color="white"
#     ),
#     showlegend=False
# )

# # Display chart
# #fig.show()
# print(maintenance_df.columns.tolist())

# # Count maintenance records by issue category
# issue_counts = maintenance_df["issue_category"].value_counts().reset_index()

# issue_counts.columns = ["issue_category", "record_count"]

# # Create donut chart
# fig = px.pie(
#     issue_counts,
#     names="issue_category",
#     values="record_count",
#     title="Maintenance Records by Issue Category",
#     hole=0.55,
#     color_discrete_sequence=[
#         "#263F73",
#         "#20BFA9",
#         "#3B82A0",
#         "#64748B",
#         "#8B9BB4",
#         "#A78BFA"
#     ],
#     template="plotly_dark"
# )

# # Customize appearance
# fig.update_traces(
#     textinfo="label+percent",
#     textposition="inside",
#     marker=dict(line=dict(color="#101827", width=3))
# )

# fig.update_layout(
#     title_x=0.5,
#     title_font_size=22,
#     paper_bgcolor="#101827",
#     font=dict(family="Arial", size=13, color="white"),
#     showlegend=False
# )

# #fig.show()

# # ---- Chart 4: Share of Total Maintenance Cost by Issue Category ----
# cost_by_issue = (
#     maintenance_df.groupby("issue_category")["maintenance_cost"]
#     .sum()
#     .round(2)
#     .reset_index()
#     .sort_values("maintenance_cost", ascending=False)
# )

# fig = px.pie(
#     cost_by_issue,
#     names="issue_category",
#     values="maintenance_cost",
#     hole=0.55,
#     color_discrete_sequence=[
#         "#20BFA9", "#263F73", "#1A8F80", "#3A5A9B", "#14665C", "#5B7FBF"
#     ],
# )

# fig.update_traces(
#     textinfo="label+percent",
#     textfont_color="white",
#     marker=dict(line=dict(color="#101827", width=3)),
# )

# fig.update_layout(
#     title="Share of Total Maintenance Cost by Issue Category",
#     paper_bgcolor="#101827",
#     plot_bgcolor="#172033",
#     font_color="white",
# )

# #fig.show()


# # Chart 7: Maintenance Records Over Time

# # Convert start_date into datetime format
# maintenance_df["start_date"] = pd.to_datetime(
#     maintenance_df["start_date"],
#     errors="coerce"
# )

# # Group records by month and count them
# monthly_maintenance = (
#     maintenance_df
#     .dropna(subset=["start_date"])
#     .groupby(maintenance_df["start_date"].dt.to_period("M"))
#     .size()
#     .reset_index(name="record_count")
# )

# # Convert monthly periods into dates for Plotly
# monthly_maintenance["start_date"] = (
#     monthly_maintenance["start_date"].dt.to_timestamp()
# )

# # Create line chart
# fig7 = px.line(
#     monthly_maintenance,
#     x="start_date",
#     y="record_count",
#     title="Monthly Maintenance Records",
#     markers=True,
#     template="plotly_dark"
# )

# fig7.update_traces(
#     line=dict(color="#20BFA9", width=3),
#     marker=dict(size=9)
# )

# fig7.update_layout(
#     title_x=0.5,
#     title_font_size=22,
#     xaxis_title="Month",
#     yaxis_title="Number of Maintenance Records",
#     plot_bgcolor="#172033",
#     paper_bgcolor="#101827",
#     font=dict(family="Arial", size=13, color="white")
# )
# SHOW_MAINTANENCE_STATUS: True
# if SHOW_MAINTANENCE_STATUS:
#     fig7.show()

# print(equipment_df.columns.tolist())
# print(equipment_df.head())


#-------------------------------------------------------------------------------




import pandas as pd
from db_connection import connection

# 1. Connect to MySQL

print("Successfully connected to MySQL!")

# 2. Load both tables into DataFrames
vehicles_df = pd.read_sql("SELECT * FROM vehicles", connection)
units_df = pd.read_sql("SELECT * FROM units", connection)
df = pd.read_sql("SELECT * FROM vehicles", connection)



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
print(merged_data.head().to_string(index=False))

# 6. Display merged DataFrame information
print("\nMerged Data Shape:")
print(merged_data.shape)

print("\nMerged Data Columns:")
print(merged_data.columns.tolist())

# 7. Count vehicles by unit
vehicle_count = merged_data.groupby("unit_id").size()

print("\nVehicle Count by Unit:")
print(vehicle_count)

# Create mileage category

df["mileage_category"] = df["mileage"].apply(
    lambda x: "High Mileage" if x > 100000 else "Normal Mileage"
)

# Display mileage category

print("\nMileage Category:")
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
    ].head().to_string(index=False)

)
status_count = df["status"].value_counts()

print(status_count.sort_values(ascending=True))
df["mileage"] = df["mileage"].astype(float)
print(df.dtypes)

status_summary = df["status"].value_counts()

print(status_summary.sort_values(ascending=False))


# Load all 9 tables from MySQL




locations_df = pd.read_sql("SELECT * FROM locations", connection)
units_df = pd.read_sql("SELECT * FROM units", connection)
vehicles_df = pd.read_sql("SELECT * FROM vehicles", connection)
maintenance_df = pd.read_sql("SELECT * FROM maintenance_records", connection)
equipment_df = pd.read_sql("SELECT * FROM equipment", connection)
inventory_df = pd.read_sql("SELECT * FROM inventory_items", connection)
transactions_df = pd.read_sql("SELECT * FROM inventory_transactions", connection)
requests_df = pd.read_sql("SELECT * FROM supply_requests", connection)
request_items_df = pd.read_sql("SELECT * FROM supply_request_items", connection)

connection.close()

print("All 9 tables loaded successfully!")


# Display table names, shapes and columns

tables = {
    "Locations": locations_df,
    "Units": units_df,
    "Vehicles": vehicles_df,
    "Maintenance": maintenance_df,
    "Equipment": equipment_df,
    "Inventory": inventory_df,
    "Transactions": transactions_df,
    "Supply Requests": requests_df,
    "Request Items": request_items_df
}

for name, data in tables.items():
    print(f"\n{name}")
    print("Shape:", data.shape)
    print("Columns:", data.columns.tolist())


# import plotly to strat visulaization and graph 

import pandas as pd
import plotly.express as px

# Store every chart here by number; only the chosen one is shown at the end
figs = {}


# Count vehicles by status
status_count = vehicles_df["status"].value_counts().reset_index()

# Create a customised bar chart
fig = px.bar(
    status_count,
    x="status",
    y="count",
    title="Vehicle Distribution by Status",
    text="count",
    color="status",
    color_discrete_map={
        "Operational": "#00C896",
        "Under Maintenance": "#FFB547",
        "Inactive": "#FF5C5C"
    },
    template="plotly_dark"
)

# Customise chart layout
fig.update_layout(
    title_x=0.5,
    title_font_size=22,
    xaxis_title="Vehicle Status",
    yaxis_title="Number of Vehicles",
    plot_bgcolor="#172033",
    paper_bgcolor="#101827",
    font=dict(
        family="Arial",
        size=13,
        color="white"
    ),
    showlegend=False
)

figs[1] = fig



# Count vehicles by type
type_count = vehicles_df["vehicle_type"].value_counts().reset_index()

# Create bar chart
fig = px.bar(
    type_count,
    x="vehicle_type",
    y="count",
    title="Vehicle Distribution by Type",
    text="count",
    color="vehicle_type",
    color_discrete_sequence=["#263F73", "#20BFA9"],
    template="plotly_dark"
)

# Customise chart appearance
fig.update_layout(
    title_x=0.5,
    title_font_size=22,
    xaxis_title="Vehicle Type",
    yaxis_title="Number of Vehicles",
    plot_bgcolor="#172033",
    paper_bgcolor="#101827",
    font=dict(
        family="Arial",
        size=13,
        color="white"
    ),
    showlegend=False
)

figs[2] = fig


# Calculate average mileage for each vehicle type
mileage_analysis = vehicles_df.groupby("vehicle_type")["mileage"].mean().reset_index()

# Create bar chart
fig = px.bar(
    mileage_analysis,
    x="vehicle_type",
    y="mileage",
    title="Average Mileage by Vehicle Type",
    text_auto=".0f",
    color="vehicle_type",
    color_discrete_sequence=["#263F73", "#20BFA9"],
    template="plotly_dark"
)

# Customise chart appearance
fig.update_layout(
    title_x=0.5,
    title_font_size=22,
    xaxis_title="Vehicle Type",
    yaxis_title="Average Mileage",
    plot_bgcolor="#172033",
    paper_bgcolor="#101827",
    font=dict(
        family="Arial",
        size=13,
        color="white"
    ),
    showlegend=False
)

figs[3] = fig


# Count maintenance records by status
maintenance_count = maintenance_df["status"].value_counts().reset_index()

# Create interactive bar chart
fig = px.bar(
    maintenance_count,
    x="status",
    y="count",
    title="Maintenance Records by Status",
    text="count",
    color="status",
    color_discrete_sequence=["#263F73", "#20BFA9"],
    template="plotly_dark"
)

# Customise chart appearance
fig.update_layout(
    title_x=0.5,
    title_font_size=22,
    xaxis_title="Maintenance Status",
    yaxis_title="Number of Records",
    plot_bgcolor="#172033",
    paper_bgcolor="#101827",
    font=dict(
        family="Arial",
        size=13,
        color="white"
    ),
    showlegend=False
)

figs[4] = fig
print(maintenance_df.columns.tolist())

# Count maintenance records by issue category
issue_counts = maintenance_df["issue_category"].value_counts().reset_index()

issue_counts.columns = ["issue_category", "record_count"]

# Create donut chart
fig = px.pie(
    issue_counts,
    names="issue_category",
    values="record_count",
    title="Maintenance Records by Issue Category",
    hole=0.55,
    color_discrete_sequence=[
        "#263F73",
        "#20BFA9",
        "#3B82A0",
        "#64748B",
        "#8B9BB4",
        "#A78BFA"
    ],
    template="plotly_dark"
)

# Customize appearance
fig.update_traces(
    textinfo="label+percent",
    textposition="inside",
    marker=dict(line=dict(color="#101827", width=3))
)

fig.update_layout(
    title_x=0.5,
    title_font_size=22,
    paper_bgcolor="#101827",
    font=dict(family="Arial", size=13, color="white"),
    showlegend=False
)

figs[5] = fig

# ---- Chart 4: Share of Total Maintenance Cost by Issue Category ----
cost_by_issue = (
    maintenance_df.groupby("issue_category")["maintenance_cost"]
    .sum()
    .round(2)
    .reset_index()
    .sort_values("maintenance_cost", ascending=False)
)

fig = px.pie(
    cost_by_issue,
    names="issue_category",
    values="maintenance_cost",
    hole=0.55,
    color_discrete_sequence=[
        "#20BFA9", "#263F73", "#1A8F80", "#3A5A9B", "#14665C", "#5B7FBF"
    ],
)

fig.update_traces(
    textinfo="label+percent",
    textfont_color="white",
    marker=dict(line=dict(color="#101827", width=3)),
)

fig.update_layout(
    title="Share of Total Maintenance Cost by Issue Category",
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
)

figs[6] = fig


# Chart 7: Maintenance Records Over Time

# Convert start_date into datetime format
maintenance_df["start_date"] = pd.to_datetime(
    maintenance_df["start_date"],
    errors="coerce"
)

# Group records by month and count them
monthly_maintenance = (
    maintenance_df
    .dropna(subset=["start_date"])
    .groupby(maintenance_df["start_date"].dt.to_period("M"))
    .size()
    .reset_index(name="record_count")
)

# Convert monthly periods into dates for Plotly
monthly_maintenance["start_date"] = (
    monthly_maintenance["start_date"].dt.to_timestamp()
)

# Create line chart
fig7 = px.line(
    monthly_maintenance,
    x="start_date",
    y="record_count",
    title="Monthly Maintenance Records",
    markers=True,
    template="plotly_dark"
)

fig7.update_traces(
    line=dict(color="#20BFA9", width=3),
    marker=dict(size=9)
)

fig7.update_layout(
    title_x=0.5,
    title_font_size=22,
    xaxis_title="Month",
    yaxis_title="Number of Maintenance Records",
    plot_bgcolor="#172033",
    paper_bgcolor="#101827",
    font=dict(family="Arial", size=13, color="white")
)


figs[7] = fig


# ---- Choose which chart to display ----
# Set a number (1-7), or a list like [1, 3], or "all"
# 1 Status | 2 Type | 3 Avg Mileage | 4 Maint. Status
# 5 Issue Category | 6 Cost Share | 7 Monthly Records
# figs = {}

# # Existing charts
# figs[1] = fig
# figs[2] = fig
# figs[3] = fig
# figs[4] = fig
# figs[5] = fig
# figs[6] = fig
# figs[7] = fig

# # New equipment charts
# figs[8] = fig
# figs[9] = fig

# Chart selection code comes here



# Chart selection code comes here

# choice = input("Enter fig number (1-9), numbers like 1,3 or 'all': ").strip().lower()

# if choice == "all":
#     SHOW_FIG = "all"
# else:
#     try:
#         SHOW_FIG = [int(x) for x in choice.replace("fig", "").split(",")]
#     except ValueError:
#         print("Invalid input. Please enter numbers like 2 or 1,3 or all.")
#         SHOW_FIG = []

# if SHOW_FIG == "all":
#     selected = list(figs)
# elif isinstance(SHOW_FIG, int):
#     selected = [SHOW_FIG]
# else:
#     selected = list(SHOW_FIG)

# for n in selected:
#     if n in figs:
#         print(f"Displaying chart {n}")
#         figs[n].show()
#     else:
#         print(f"Fig {n} does not exist. Choose from {sorted(figs)}")


print("\nEquipment Condition Distribution:")
print(equipment_df["condition_status"].value_counts())

print("\nEquipment Availability Distribution:")
print(equipment_df["status"].value_counts())


# Chart 8: Equipment Distribution by Condition

condition_counts = (
    equipment_df["condition_status"]
    .value_counts()
    .reset_index()
)

condition_counts.columns = ["condition_status", "equipment_count"]

fig8 = px.bar(
    condition_counts,
    x="condition_status",
    y="equipment_count",
    title="Equipment Distribution by Condition",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig8.update_traces(
    text="equipment_count",
    textposition="outside"
)

fig8.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Condition",
    yaxis_title="Number of Equipment"
)

figs[8] = fig8


# Chart 9: Equipment Distribution by Availability

availability_counts = (
    equipment_df["status"]
    .value_counts()
    .reset_index()
)

availability_counts.columns = ["status", "equipment_count"]

fig9 = px.bar(
    availability_counts,
    x="status",
    y="equipment_count",
    title="Equipment Distribution by Availability",
    color_discrete_sequence=["#263F73"],
    template="plotly_dark"
)

fig9.update_traces(
    text="equipment_count",
    textposition="outside"
)

fig9.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Availability Status",
    yaxis_title="Number of Equipment"
)

figs[9] = fig9
print("\nInventory Category Distribution:")
print(inventory_df["category"].value_counts())

print("\nInventory Criticality Distribution:")
print(inventory_df["criticality"].value_counts())

print("\nInventory Item Details:")
print(inventory_df[["item_name", "unit_cost", "reorder_level"]].describe())


category_counts = (
    inventory_df["category"]
    .value_counts()
    .reset_index()
)
category_counts.columns = ["category", "item_count"]

fig10 = px.bar(
    category_counts,
    x="category",
    y="item_count",
    title="Inventory Distribution by Category",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig10.update_traces(text="item_count", textposition="outside")
fig10.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Category",
    yaxis_title="Number of Items"
)

figs[10] = fig10


criticality_counts = (
    inventory_df["criticality"]
    .value_counts()
    .reset_index()
)
criticality_counts.columns = ["criticality", "item_count"]

fig11 = px.pie(
    criticality_counts,
    names="criticality",
    values="item_count",
    hole=0.55,
    title="Inventory Distribution by Criticality",
    color_discrete_sequence=["#20BFA9", "#263F73", "#5B7FBF"],
    template="plotly_dark"
)

fig11.update_traces(
    textinfo="label+percent",
    marker=dict(line=dict(color="#101827", width=3))
)

fig11.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white"
)

figs[11] = fig11


fig12 = px.histogram(
    inventory_df,
    x="unit_cost",
    nbins=10,
    title="Distribution of Inventory Unit Costs",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig12.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Unit Cost",
    yaxis_title="Number of Items"
)

figs[12] = fig12


fig13 = px.histogram(
    inventory_df,
    x="reorder_level",
    nbins=10,
    title="Distribution of Inventory Reorder Levels",
    color_discrete_sequence=["#263F73"],
    template="plotly_dark"
)

fig13.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Reorder Level",
    yaxis_title="Number of Items"
)

figs[13] = fig13

print("\nInventory Transactions Analysis:")
print(transactions_df.head())

print("\nTransaction Type Distribution:")
print(transactions_df["transaction_type"].value_counts())

print("\nTransaction Quantity Details:")
print(transactions_df["quantity"].describe())

print("\nTransaction Date Range:")
print(transactions_df["transaction_date"].min())
print(transactions_df["transaction_date"].max())

transaction_counts = transactions_df["transaction_type"].value_counts().reset_index()
transaction_counts.columns = ["transaction_type", "count"]

fig14 = px.bar(
    transaction_counts,
    x="transaction_type",
    y="count",
    title="Inventory Transactions by Type",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig14.update_traces(text="count", textposition="outside")

fig14.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Transaction Type",
    yaxis_title="Number of Transactions"
)

figs[14] = fig14

fig15 = px.histogram(
    transactions_df,
    x="quantity",
    nbins=10,
    title="Distribution of Transaction Quantities",
    color_discrete_sequence=["#263F73"],
    template="plotly_dark"
)

fig15.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Transaction Quantity",
    yaxis_title="Number of Transactions"
)

figs[15] = fig15

transactions_df["transaction_date"] = pd.to_datetime(transactions_df["transaction_date"])

transactions_df["year"] = transactions_df["transaction_date"].dt.year

yearly_transactions = transactions_df["year"].value_counts().sort_index().reset_index()
yearly_transactions.columns = ["year", "transaction_count"]

fig16 = px.bar(
    yearly_transactions,
    x="year",
    y="transaction_count",
    title="Inventory Transactions by Year",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig16.update_traces(text="transaction_count", textposition="outside")

fig16.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Year",
    yaxis_title="Number of Transactions"
)

figs[16] = fig16

print("\nSupply Requests Analysis:")
print(requests_df.head())

print("\nRequest Status Distribution:")
print(requests_df["status"].value_counts())

print("\nRequest Priority Distribution:")
print(requests_df["priority"].value_counts())

print("\nRequest Date Range:")
print(requests_df["request_date"].min())
print(requests_df["request_date"].max())

print("\nRequired Date Details:")
print(requests_df[["request_date", "required_date"]].head())

status_counts = requests_df["status"].value_counts().reset_index()
status_counts.columns = ["status", "count"]

fig17 = px.bar(
    status_counts,
    x="status",
    y="count",
    title="Supply Requests by Status",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig17.update_traces(text="count", textposition="outside")

fig17.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Request Status",
    yaxis_title="Number of Requests"
)

figs[17] = fig17

priority_counts = requests_df["priority"].value_counts().reset_index()
priority_counts.columns = ["priority", "count"]

fig18 = px.pie(
    priority_counts,
    names="priority",
    values="count",
    hole=0.55,
    title="Supply Requests by Priority",
    color_discrete_sequence=["#20BFA9", "#263F73", "#5B7FBF"],
    template="plotly_dark"
)

fig18.update_traces(
    textinfo="label+percent",
    marker=dict(line=dict(color="#101827", width=3))
)

fig18.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white"
)

figs[18] = fig18

requests_df["request_date"] = pd.to_datetime(requests_df["request_date"])

requests_df["year"] = requests_df["request_date"].dt.year

yearly_requests = requests_df["year"].value_counts().sort_index().reset_index()
yearly_requests.columns = ["year", "request_count"]

fig19 = px.bar(
    yearly_requests,
    x="year",
    y="request_count",
    title="Supply Requests by Year",
    color_discrete_sequence=["#263F73"],
    template="plotly_dark"
)

fig19.update_traces(text="request_count", textposition="outside")

fig19.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Year",
    yaxis_title="Number of Requests"
)

figs[19] = fig19


print("\nSupply Request Items Analysis:")
print(request_items_df.head())

print("\nRequested Quantity Details:")
print(request_items_df["quantity_requested"].describe())

print("\nFulfilled Quantity Details:")
print(request_items_df["quantity_fulfilled"].describe())

print("\nTotal Quantity Requested:")
print(request_items_df["quantity_requested"].sum())

print("\nTotal Quantity Fulfilled:")
print(request_items_df["quantity_fulfilled"].sum())

quantity_comparison = pd.DataFrame({
    "Type": ["Requested", "Fulfilled"],
    "Quantity": [
        request_items_df["quantity_requested"].sum(),
        request_items_df["quantity_fulfilled"].sum()
    ]
})

fig20 = px.bar(
    quantity_comparison,
    x="Type",
    y="Quantity",
    title="Total Quantity Requested vs Fulfilled",
    color_discrete_sequence=["#20BFA9"],
    template="plotly_dark"
)

fig20.update_traces(text="Quantity", textposition="outside")

fig20.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="",
    yaxis_title="Total Quantity"
)

figs[20] = fig20

request_items_df["unfulfilled_quantity"] = (
    request_items_df["quantity_requested"] -
    request_items_df["quantity_fulfilled"]
)

fig21 = px.histogram(
    request_items_df,
    x="unfulfilled_quantity",
    nbins=10,
    title="Distribution of Unfulfilled Quantities",
    color_discrete_sequence=["#263F73"],
    template="plotly_dark"
)

fig21.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#172033",
    font_color="white",
    xaxis_title="Unfulfilled Quantity",
    yaxis_title="Number of Records"
)

figs[21] = fig21

# ////////////////////////////////////////////////////////////////////////////////////

choice = input("Enter fig number (1-21), numbers like 1,3 or 'all': ").strip().lower()

if choice == "all":
    SHOW_FIG = "all"
else:
    try:
        SHOW_FIG = [int(x) for x in choice.replace("fig", "").split(",")]
    except ValueError:
        print("Invalid input. Please enter numbers like 2 or 1,3 or all.")
        SHOW_FIG = []

if SHOW_FIG == "all":
    selected = list(figs)
elif isinstance(SHOW_FIG, int):
    selected = [SHOW_FIG]
else:
    selected = list(SHOW_FIG)

for n in selected:
    if n in figs:
        print(f"Displaying chart {n}")
        figs[n].show()
    else:
        print(f"Fig {n} does not exist. Choose from {sorted(figs)}")

