# # # import pandas as pd


# # # def profile_dataset(df):

# # #     print("DATASET OVERVIEW")

# # #     print("Rows:", df.shape[0])
# # #     print("Columns:", df.shape[1])

# # #     print("\nColumn Names:")
# # #     print(df.columns.tolist())

# # #     print("\nData Types:")
# # #     print(df.dtypes)


# # #     print("\nMISSING VALUES")

# # #     missing_count = df.isna().sum()
# # #     missing_percentage = (missing_count / len(df)) * 100

# # #     print(missing_count)

# # #     print("\nMissing Percentage:")
# # #     print(missing_percentage.round(2))


# # #     print("\nDUPLICATE ROWS")

# # #     duplicate_count = df.duplicated().sum()

# # #     print("Duplicate Rows:", duplicate_count)


# # #     print("\nNUMERICAL ANALYSIS")

# # #     numerical_df = df.select_dtypes(include="number")

# # #     if numerical_df.empty:
# # #         print("No numerical columns found.")

# # #     else:
# # #         print("\nNumerical Columns:")
# # #         print(numerical_df.columns.tolist())

# # #         print("\nStatistical Summary:")
# # #         print(numerical_df.describe())


# # #     print("\nDATE DETECTION")

# # #     date_columns = []

# # #     # Initially select text columns
# # #     text_df = df.select_dtypes(
# # #         include=["str", "object", "category"]
# # #     )

# # #     for column in text_df.columns:

# # #         # Try converting values into dates
# # #         parsed_dates = pd.to_datetime(
# # #             df[column],
# # #             errors="coerce",
# # #             format="mixed"
# # #         )

# # #         valid_dates = parsed_dates.notna().sum()
# # #         total_values = df[column].notna().sum()

# # #         if total_values > 0:

# # #             date_percentage = (valid_dates / total_values) * 100

# # #             print(f"\nColumn: {column}")
# # #             print("Valid Dates:", valid_dates, "/", total_values)
# # #             print("Date Percentage:", round(date_percentage, 2), "%")

# # #             if date_percentage >= 80:
# # #                 date_columns.append(column)

# # #     print("\nPotential Date Columns:", date_columns)


# # #     # print("\nCATEGORICAL ANALYSIS")

# # #     # # Exclude detected date columns from categorical columns
# # #     # categorical_columns = [
# # #     #     column for column in text_df.columns
# # #     #     if column not in date_columns
# # #     # ]

# # #     # categorical_df = df[categorical_columns]

# # #     # if categorical_df.empty:
# # #     #     print("No categorical columns found.")

# # #     # else:
# # #     #     print("\nCategorical Columns:")
# # #     #     print(categorical_columns)

# # #     #     for column in categorical_columns:

# # #     #         print(f"\nColumn: {column}")

# # #     #         print("Unique Categories:", categorical_df[column].nunique())

# # #     #         print("Category Frequencies:")
# # #     #         print(categorical_df[column].value_counts())
# # #      print("\nCATEGORICAL ANALYSIS")

# # #   categorical_columns = [
# # #      column for column in text_df.columns
# # #       if column not in date_columns
# # #       and not df[column].isna().all()
# # # ]

# # # categorical_df = df[categorical_columns]

# # # if categorical_df.empty:
# # #     print("No categorical columns found.")

# # # else:
# # #     print("\nCategorical Columns:")
# # #     print(categorical_columns

# # #     for column in categorical_columns:
# # #         print(f"\nColumn: {column}")
# # #         print("Unique Categories:", categorical_df[column].nunique())
# # #         print("Category Frequencies:")
# # #         print(categorical_df[column].value_counts())
       
# # #         print("\nCONSOLIDATED COLUMN PROFILE")

# # #     column_profiles = []

# # #     for column in df.columns:

# # #         if column in numerical_df.columns:
# # #             detected_type = "Numerical"

# # #         elif column in date_columns:
# # #             detected_type = "Date"

# # #         elif column in categorical_columns:
# # #             detected_type = "Categorical"

# # #         else:
# # #             detected_type = "Other"

# # #         missing = df[column].isna().sum()
# # #         unique = df[column].nunique()

# # #         samples = df[column].dropna().unique()[:3]

# # #         column_profiles.append({
# # #             "Column": column,
# # #             "Detected Type": detected_type,
# # #             "Missing": missing,
# # #             "Unique": unique,
# # #             "Sample Values": list(samples)
# # #         })

# # #     profile_df = pd.DataFrame(column_profiles)

# # #     print(profile_df.to_string(index=False))

# # # sample_data = { 
# # #          "Remarks": [None, None, None, None, None]
# # #   }
   
# # # # sample_data = {
# # # #     "Employee": ["Aman", "Riya", "Karan", "Neha", "Rahul"],
# # # #     "Department": ["IT", "HR", "IT", "Finance", "HR"],
# # # #     "City": ["Delhi", "Mumbai", "Delhi", "Pune", "Delhi"],
# # # #     "Salary": [45000, 52000, 48000, 60000, 50000],
# # # #     "Joining_Date": [
# # # #         "2023-01-15",
# # # #         "2023-03-20",
# # # #         "2024-05-10",
# # # #         "2022-11-01",
# # # #         "2024-08-25"
# # # #     ]
  

# # # df = pd.DataFrame(sample_data)

# # # profile_dataset(df)


# # import pandas as pd


# # def profile_dataset(df):

# #     print("DATASET OVERVIEW")

# #     print("Rows:", df.shape[0])
# #     print("Columns:", df.shape[1])

# #     print("\nColumn Names:")
# #     print(df.columns.tolist())

# #     print("\nData Types:")
# #     print(df.dtypes)


# #     print("\nMISSING VALUES")

# #     missing_count = df.isna().sum()
# #     missing_percentage = (missing_count / len(df)) * 100

# #     print(missing_count)

# #     print("\nMissing Percentage:")
# #     print(missing_percentage.round(2))


# #     print("\nDUPLICATE ROWS")

# #     duplicate_count = df.duplicated().sum()

# #     print("Duplicate Rows:", duplicate_count)


# #     print("\nNUMERICAL ANALYSIS")

# #     numerical_df = df.select_dtypes(include="number")

# #     if numerical_df.empty:
# #         print("No numerical columns found.")

# #     else:
# #         print("\nNumerical Columns:")
# #         print(numerical_df.columns.tolist())

# #         print("\nStatistical Summary:")
# #         print(numerical_df.describe())


# #     print("\nDATE DETECTION")

# #     date_columns = []

# #     text_df = df.select_dtypes(
# #         include=["str", "object", "category"]
# #     )

# #     for column in text_df.columns:

# #         parsed_dates = pd.to_datetime(
# #             df[column],
# #             errors="coerce",
# #             format="mixed"
# #         )

# #         valid_dates = parsed_dates.notna().sum()
# #         total_values = df[column].notna().sum()

# #         if total_values > 0:

# #             date_percentage = (valid_dates / total_values) * 100

# #             print(f"\nColumn: {column}")
# #             print("Valid Dates:", valid_dates, "/", total_values)
# #             print("Date Percentage:", round(date_percentage, 2), "%")

# #             if date_percentage >= 80:
# #                 date_columns.append(column)

# #     print("\nPotential Date Columns:", date_columns)

# #     print("\nNUMERIC DETECTION")

# # numeric_text_columns = []
# # numeric_converted_data = {}

# # for column in text_df.columns:

# #     converted_values = pd.to_numeric(
# #         df[column],
# #         errors="coerce"
# #     )

# #     valid_numbers = converted_values.notna().sum()
# #     total_values = df[column].notna().sum()

# #     if total_values > 0:

# #         numeric_percentage = (valid_numbers / total_values) * 100

# #         print(f"\nColumn: {column}")
# #         print("Valid Numbers:", valid_numbers, "/", total_values)
# #         print("Numeric Percentage:", round(numeric_percentage, 2), "%")

# #         if numeric_percentage >= 80:
# #             numeric_text_columns.append(column)
# #             numeric_converted_data[column] = converted_values

# #     print("\nCATEGORICAL ANALYSIS")

# #     categorical_columns = [
# #         column for column in text_df.columns
# #         if column not in date_columns
# #         and not df[column].isna().all()
# #     ]

# #     categorical_df = df[categorical_columns]

# #     if categorical_df.empty:
# #         print("No categorical columns found.")

# #     else:
# #         print("\nCategorical Columns:")
# #         print(categorical_columns)

# #         for column in categorical_columns:
# #             print(f"\nColumn: {column}")
# #             print("Unique Categories:", categorical_df[column].nunique())
# #             print("Category Frequencies:")
# #             print(categorical_df[column].value_counts())


# #     print("\nCONSOLIDATED COLUMN PROFILE")

# #     column_profiles = []

# #     for column in df.columns:

# #         if df[column].isna().all():
# #             detected_type = "Empty"

# #         elif column in numerical_df.columns:
# #             detected_type = "Numerical"

# #         elif column in date_columns:
# #             detected_type = "Date"

# #         elif column in categorical_columns:
# #             detected_type = "Categorical"

# #         else:
# #             detected_type = "Other"

# #         missing = df[column].isna().sum()
# #         unique = df[column].nunique()

# #         samples = df[column].dropna().unique()[:3]

# #         column_profiles.append({
# #             "Column": column,
# #             "Detected Type": detected_type,
# #             "Missing": missing,
# #             "Unique": unique,
# #             "Sample Values": list(samples)
# #         })

# #     profile_df = pd.DataFrame(column_profiles)

# #     print(profile_df.to_string(index=False))


# # # sample_data = {
# # #     "Remarks": [None, None, None, None, None]
# # sample_data = {
# #     "Quantity": ["10", "20", "unknown", "30", None],
# #     "Department": ["IT", "HR", "IT", "Finance", "HR"]
# # }



# # # sample_data = {
# # #     "Employee": ["Aman", "Riya", "Karan", "Neha", "Rahul"],
# # #     "Department": ["IT", "HR", "IT", "Finance", "HR"],
# # #     "City": ["Delhi", "Mumbai", "Delhi", "Pune", "Delhi"],
# # #     "Salary": [45000, 52000, 48000, 60000, 50000],
# # #     "Joining_Date": [
# # #         "2023-01-15",
# # #         "2023-03-20",
# # #         "2024-05-10",
# # #         "2022-11-01",
# # #         "2024-08-25"
# # #     ]
# # # }

# # df = pd.DataFrame(sample_data)

# # profile_dataset(df)

# import pandas as pd


# def profile_dataset(df):

#     print("DATASET OVERVIEW")

#     print("Rows:", df.shape[0])
#     print("Columns:", df.shape[1])

#     print("\nColumn Names:")
#     print(df.columns.tolist())

#     print("\nData Types:")
#     print(df.dtypes)


#     print("\nMISSING VALUES")

#     missing_count = df.isna().sum()
#     missing_percentage = (missing_count / len(df)) * 100

#     print(missing_count)

#     print("\nMissing Percentage:")
#     print(missing_percentage.round(2))


#     print("\nDUPLICATE ROWS")

#     duplicate_count = df.duplicated().sum()

#     print("Duplicate Rows:", duplicate_count)


#     print("\nNUMERICAL ANALYSIS")

#     numerical_df = df.select_dtypes(include="number")

#     if numerical_df.empty:
#         print("No numerical columns found.")

#     else:
#         print("\nNumerical Columns:")
#         print(numerical_df.columns.tolist())

#         print("\nStatistical Summary:")
#         print(numerical_df.describe())


#     # Identify text columns
#     text_df = df.select_dtypes(
#         include=["str", "object", "category"]
#     )


#     print("\nDATE DETECTION")

#     date_columns = []

#     for column in text_df.columns:

#         parsed_dates = pd.to_datetime(
#             df[column],
#             errors="coerce",
#             format="mixed"
#         )

#         valid_dates = parsed_dates.notna().sum()
#         total_values = df[column].notna().sum()

#         if total_values > 0:

#             date_percentage = (valid_dates / total_values) * 100

#             print(f"\nColumn: {column}")
#             print("Valid Dates:", valid_dates, "/", total_values)
#             print("Date Percentage:", round(date_percentage, 2), "%")

#             if date_percentage >= 80:
#                 date_columns.append(column)

#     print("\nPotential Date Columns:", date_columns)


#     # NUMERIC DETECTION

#     print("\nNUMERIC DETECTION")

#     numeric_text_columns = []
#     numeric_converted_data = {}

#     for column in text_df.columns:

#         converted_values = pd.to_numeric(
#             df[column],
#             errors="coerce"
#         )

#         valid_numbers = converted_values.notna().sum()
#         total_values = df[column].notna().sum()

#         if total_values > 0:

#             numeric_percentage = (valid_numbers / total_values) * 100

#             print(f"\nColumn: {column}")
#             print("Valid Numbers:", valid_numbers, "/", total_values)
#             print("Numeric Percentage:", round(numeric_percentage, 2), "%")

#             if numeric_percentage >= 70:
#                 numeric_text_columns.append(column)
#                 numeric_converted_data[column] = converted_values


#     # CATEGORICAL ANALYSIS

#     print("\nCATEGORICAL ANALYSIS")

#     categorical_columns = [
#         column for column in text_df.columns
#         if column not in date_columns
#         and column not in numeric_text_columns
#         and not df[column].isna().all()
#     ]

#     categorical_df = df[categorical_columns]

#     if categorical_df.empty:
#         print("No categorical columns found.")

#     else:
#         print("\nCategorical Columns:")
#         print(categorical_columns)

#         for column in categorical_columns:

#             print(f"\nColumn: {column}")
#             print("Unique Categories:", categorical_df[column].nunique())
#             print("Category Frequencies:")
#             print(categorical_df[column].value_counts())


#     # CONSOLIDATED COLUMN PROFILE

#     print("\nCONSOLIDATED COLUMN PROFILE")

#     column_profiles = []

#     for column in df.columns:

#         if df[column].isna().all():
#             detected_type = "Empty"

#         elif column in numerical_df.columns or column in numeric_text_columns:
#             detected_type = "Numerical"

#         elif column in date_columns:
#             detected_type = "Date"

#         elif column in categorical_columns:
#             detected_type = "Categorical"

#         else:
#             detected_type = "Other"

#         missing = df[column].isna().sum()
#         unique = df[column].nunique()

#         samples = df[column].dropna().unique()[:3]

#         column_profiles.append({
#             "Column": column,
#             "Detected Type": detected_type,
#             "Missing": missing,
#             "Unique": unique,
#             "Sample Values": list(samples)
#         })

#     profile_df = pd.DataFrame(column_profiles)

#     print(profile_df.to_string(index=False))

# #/////////////////////////////////////////////////////////////////////////
#     # print("Automatic_numerical_analysis")

#     # def automatic_numerical_analysis(df, numeric_converted_data):

     
#     #  numerical_df = df.select_dtypes(include="number")

#     # if numerical_df.empty:
#     #     print("No numerical columns available for analysis.")

#     # else:
#     #     print("\nAUTOMATIC NUMERICAL ANALYSIS")

#     #     for column in numerical_df.columns:

#     #         print(f"\nColumn: {column}")

#     #         print("Total:", numerical_df[column].sum())
#     #         print("Average:", numerical_df[column].mean())
#     #         print("Minimum:", numerical_df[column].min())
#     #         print("Maximum:", numerical_df[column].max())
#     #         print("Median:", numerical_df[column].median())

# # TEST DATASET

# sample_data = {
#     "Employee": ["Aman", "Riya", "Karan", "Neha", "Rahul"],
#     "Team strenth":["10","20","unknown","40",None],
#     "Salary": [45000, 52000, 48000, 60000, 50000],
#     "Age": [22, 24, 23, 25, 26],
#     "Experience": [1, 2, 1, 3, 4]
# }



# df = pd.DataFrame(sample_data)

# profile_dataset(df)


# def automatic_numerical_analysis(df, numeric_converted_data):

#     numerical_df = df.select_dtypes(include="number").copy()

#     for column in numeric_converted_data:
#         numerical_df[column] = numeric_converted_data[column]

#     print("\nAUTOMATIC NUMERICAL ANALYSIS")

#     for column in numerical_df.columns:

#         print(f"\nColumn: {column}")

#         print("Total:", numerical_df[column].sum())
#         print("Average:", numerical_df[column].mean())
#         print("Minimum:", numerical_df[column].min())
#         print("Maximum:", numerical_df[column].max())
#         print("Median:", numerical_df[column].median())
#////////////////////////////////////////////////////////////////////////////////

import pandas as pd


# =====================================================
# FUNCTION 1: DATASET PROFILER
# =====================================================

def profile_dataset(df):

    print("DATASET OVERVIEW")

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)


    # MISSING VALUES

    print("\nMISSING VALUES")

    missing_count = df.isna().sum()
    missing_percentage = (missing_count / len(df)) * 100

    print(missing_count)

    print("\nMissing Percentage:")
    print(missing_percentage.round(2))


    # DUPLICATE ROWS

    print("\nDUPLICATE ROWS")

    duplicate_count = df.duplicated().sum()

    print("Duplicate Rows:", duplicate_count)


    # ORIGINAL NUMERICAL COLUMNS

    numerical_df = df.select_dtypes(include="number")

    if numerical_df.empty:
        print("\nNo original numerical columns found.")

    else:
        print("\nORIGINAL NUMERICAL ANALYSIS")
        print("\nNumerical Columns:")
        print(numerical_df.columns.tolist())

        print("\nStatistical Summary:")
        print(numerical_df.describe())


    # IDENTIFY TEXT COLUMNS

    text_df = df.select_dtypes(
        include=["str", "object", "category"]
    )


    # DATE DETECTION

    print("\nDATE DETECTION")

    date_columns = []

    for column in text_df.columns:

        parsed_dates = pd.to_datetime(
            df[column],
            errors="coerce",
            format="mixed"
        )

        valid_dates = parsed_dates.notna().sum()
        total_values = df[column].notna().sum()

        if total_values > 0:

            date_percentage = (valid_dates / total_values) * 100

            print(f"\nColumn: {column}")
            print("Valid Dates:", valid_dates, "/", total_values)
            print("Date Percentage:", round(date_percentage, 2), "%")

            if date_percentage >= 80:
                date_columns.append(column)

    print("\nPotential Date Columns:", date_columns)


    # NUMERIC DETECTION

    print("\nNUMERIC DETECTION")

    numeric_text_columns = []
    numeric_converted_data = {}

    for column in text_df.columns:

        converted_values = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        valid_numbers = converted_values.notna().sum()
        total_values = df[column].notna().sum()

        if total_values > 0:

            numeric_percentage = (valid_numbers / total_values) * 100

            print(f"\nColumn: {column}")
            print("Valid Numbers:", valid_numbers, "/", total_values)
            print("Numeric Percentage:", round(numeric_percentage, 2), "%")

            if numeric_percentage >= 70:
                numeric_text_columns.append(column)
                numeric_converted_data[column] = converted_values


    # CATEGORICAL ANALYSIS

    print("\nCATEGORICAL ANALYSIS")

    categorical_columns = [
        column for column in text_df.columns
        if column not in date_columns
        and column not in numeric_text_columns
        and not df[column].isna().all()
    ]

    categorical_df = df[categorical_columns]

    if categorical_df.empty:
        print("No categorical columns found.")

    else:
        print("\nCategorical Columns:")
        print(categorical_columns)

        for column in categorical_columns:

            print(f"\nColumn: {column}")
            print("Unique Categories:", categorical_df[column].nunique())
            print("Category Frequencies:")
            print(categorical_df[column].value_counts())


    # CONSOLIDATED COLUMN PROFILE

    print("\nCONSOLIDATED COLUMN PROFILE")

    column_profiles = []

    for column in df.columns:

        if df[column].isna().all():
            detected_type = "Empty"

        elif column in numerical_df.columns or column in numeric_text_columns:
            detected_type = "Numerical"

        elif column in date_columns:
            detected_type = "Date"

        elif column in categorical_columns:
            detected_type = "Categorical"

        else:
            detected_type = "Other"

        missing = df[column].isna().sum()
        unique = df[column].nunique()

        samples = df[column].dropna().unique()[:3]

        column_profiles.append({
            "Column": column,
            "Detected Type": detected_type,
            "Missing": missing,
            "Unique": unique,
            "Sample Values": list(samples)
        })

    profile_df = pd.DataFrame(column_profiles)

    print(profile_df.to_string(index=False))


    # SEND CONVERTED NUMERICAL DATA TO THE NEXT FUNCTION

    return numeric_converted_data


# =====================================================
# FUNCTION 2: AUTOMATIC NUMERICAL ANALYSIS
# =====================================================

def automatic_numerical_analysis(df, numeric_converted_data):

    # Select original numerical columns
    numerical_df = df.select_dtypes(include="number").copy()

    # Add detected numeric-text columns
    for column in numeric_converted_data:

        numerical_df[column] = numeric_converted_data[column]

    print("\nAUTOMATIC NUMERICAL ANALYSIS")

    if numerical_df.empty:
        print("No numerical columns available for analysis.")

    else:

        for column in numerical_df.columns:

            print(f"\nColumn: {column}")

            print("Total:", numerical_df[column].sum())
            print("Average:", numerical_df[column].mean())
            print("Minimum:", numerical_df[column].min())
            print("Maximum:", numerical_df[column].max())
            print("Median:", numerical_df[column].median())


def automatic_group_analysis(df, categorical_columns, numeric_converted_data):

    # Select original numerical columns
    numerical_df = df.select_dtypes(include="number").copy()

    # Add converted numerical columns
    for column in numeric_converted_data:
        numerical_df[column] = numeric_converted_data[column]

    print("\nAUTOMATIC GROUP-WISE ANALYSIS")

    # Loop through categorical columns
    for group_column in categorical_columns:

        for value_column in numerical_df.columns:

            print(f"\nGroup: {group_column}")
            print(f"Analysis: {value_column}")

            result = df.assign(
                **{value_column: numerical_df[value_column]}
            ).groupby(group_column)[value_column].agg(
                ["sum", "mean", "count"]
            )

            print(result)


def automatic_percentage_analysis(df, categorical_columns):

    print("\nAUTOMATIC PERCENTAGE ANALYSIS")

    for column in categorical_columns:

        print(f"\nColumn: {column}")

        # Count frequency of each category
        category_counts = df[column].value_counts()

        # Calculate total count
        total = category_counts.sum()

        # Calculate percentage
        percentage = (category_counts / total) * 100

        # Combine count and percentage
        result = pd.DataFrame({
            "Count": category_counts,
            "Percentage": percentage.round(2)
        })

        print(result)


def automatic_growth_analysis(df, date_column, value_column):

    print("\nAUTOMATIC GROWTH ANALYSIS")

    # Sort data according to date
    df = df.sort_values(by=date_column).copy()

    # Get previous period's value
    df["Previous Value"] = df[value_column].shift(1)

    # Calculate growth percentage
    df["Growth Percentage"] = (
        (df[value_column] - df["Previous Value"])
        / df["Previous Value"]
    ) * 100

    print(df[[date_column, value_column,
              "Previous Value", "Growth Percentage"]])


def automatic_ranking_analysis(df, data_column, value_column):

    print("\nAUTOMATIC RANKING ANALYSIS")

    result = df[[data_column, value_column]].copy()

    result["Rank"] = result[value_column].rank(
        ascending=False,
        method="dense"
    )

    result = result.sort_values(by="Rank")

    print(result)



def automatic_correlation_analysis(df):

    print("\nAUTOMATIC CORRELATION ANALYSIS")

    numerical_df = df.select_dtypes(include="number")

    if numerical_df.shape[1] < 2:
        print("At least two numerical columns are required.")
        return

    correlation_matrix = numerical_df.corr()

    print(correlation_matrix.round(2))


def automatic_outlier_analysis(df):

    print("\nAUTOMATIC OUTLIER ANALYSIS")

    numerical_df = df.select_dtypes(include="number")

    for column in numerical_df.columns:

        Q1 = numerical_df[column].quantile(0.25)
        Q3 = numerical_df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - (1.5 * IQR)
        upper_limit = Q3 + (1.5 * IQR)

        outliers = numerical_df[
            (numerical_df[column] < lower_limit) |
            (numerical_df[column] > upper_limit)
        ][column]

        print(f"\nColumn: {column}")
        print("Lower Limit:", lower_limit)
        print("Upper Limit:", upper_limit)
        print("Outliers:", outliers.tolist())


def automatic_trend_analysis(df, date_column, value_column):

    print("\nAUTOMATIC TREND ANALYSIS")

    # Sort data chronologically
    result = df.sort_values(by=date_column).copy()

    # Calculate trend using previous value
    result["Previous Value"] = result[value_column].shift(1)

    result["Change"] = (
        result[value_column] - result["Previous Value"]
    )

    # Determine overall trend using first and last values
    first_value = result[value_column].iloc[0]
    last_value = result[value_column].iloc[-1]

    if last_value > first_value:
        trend = "Increasing"

    elif last_value < first_value:
        trend = "Decreasing"

    else:
        trend = "Stable"

    print(result)
    print("\nOverall Trend:", trend)


# =====================================================
# TEST DATASET
# =====================================================

sample_data = {

    "Employee": ["Aman", "Riya", "Karan", "Neha", "Rahul"],

    "Department": ["IT", "HR", "IT", "HR", "IT"],

    "Team strength": ["10", "20", "unknown", "40", None],

    "Salary": [45000, 52000, 48000, 60000, 50000],

    "Age": [22, 24, 23, 25, 26],

    "Experience": [1, 2, 1, 3, 4]
}


df = pd.DataFrame(sample_data)


# =====================================================
# EXECUTE BOTH FUNCTIONS
# =====================================================

numeric_data = profile_dataset(df)

automatic_numerical_analysis(df, numeric_data)

automatic_group_analysis(
    df,
    ["Department"],
    numeric_data
)
automatic_percentage_analysis(
    df,
    ["Department"]
)

growth_data = {
    "Month": ["January", "February", "March", "April"],
    "Cost": [10000, 12000, 15000, 12000]
}

growth_df = pd.DataFrame(growth_data)

growth_df["Month"] = pd.to_datetime(
    growth_df["Month"], format="%B"
)

automatic_growth_analysis(
    growth_df,
    "Month",
    "Cost"
)
ranking_data = {
    "Department": ["IT", "HR", "Finance", "Marketing"],
    "Expenditure": [80000, 40000, 60000, 90000]
}

ranking_df = pd.DataFrame(ranking_data)

automatic_ranking_analysis(
    ranking_df,
    "Department",
    "Expenditure"
)

correlation_data = {
    "Mileage": [10000, 20000, 30000, 40000, 50000],
    "Maintenance_Cost": [2000, 4000, 3000, 8000, 10000],
    "Age": [2, 4, 6, 1, 10]
}

correlation_df = pd.DataFrame(correlation_data)

automatic_correlation_analysis(correlation_df)

outlier_data = {
    "Salary": [30000, 32000, 31000, 33000, 35000, 150000],
    "Age": [22, 23, 24, 25, 26, 27]
}

outlier_df = pd.DataFrame(outlier_data)

automatic_outlier_analysis(outlier_df)

trend_data = {
    "Month": ["January", "February", "March", "April", "May"],
    "Cost": [10000, 12000, 15000, 13000, 18000]
}

trend_df = pd.DataFrame(trend_data)

trend_df["Month"] = pd.to_datetime(
    trend_df["Month"], format="%B"
)

automatic_trend_analysis(
    trend_df,
    "Month",
    "Cost"
)


def automatic_moving_average(df, data_column, value_column, window=3):

    print("\nAUTOMATIC MOVING AVERAGE ANALYSIS")

    result = df.sort_values(by=data_column).copy()

    result["Moving Average"] = (
        result[value_column].rolling(window=window).mean()
    )

    print(result)
# /////////////////////////////////////////////////////
"""Universal dataset profiling for Logistics Intelligence.

Import-safe: this module does not run sample analyses or print test data
unless profile_dataset() is explicitly called.
"""
import pandas as pd

DATE_DETECTION_THRESHOLD = 80
NUMERIC_TEXT_THRESHOLD = 70


def profile_dataset(df, verbose=True):
    """Profile a DataFrame and return reusable schema metadata."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("profile_dataset() expects a pandas DataFrame.")
    if df.empty:
        raise ValueError("The dataset has no rows.")
    if df.columns.duplicated().any():
        raise ValueError("The dataset contains duplicate column names.")

    numeric_df = df.select_dtypes(include="number").copy()
    text_df = df.select_dtypes(include=["object", "category", "string"]).copy()

    date_columns = []
    for col in text_df.columns:
        non_null = df[col].dropna()
        if non_null.empty:
            continue
        parsed = pd.to_datetime(non_null, errors="coerce", format="mixed")
        if parsed.notna().mean() * 100 >= DATE_DETECTION_THRESHOLD:
            date_columns.append(col)

    numeric_text_columns = []
    numeric_converted_data = {}
    for col in text_df.columns:
        if col in date_columns:
            continue
        non_null = df[col].notna()
        if not non_null.any():
            continue
        converted = pd.to_numeric(df[col], errors="coerce")
        valid_pct = converted[non_null].notna().mean() * 100
        if valid_pct >= NUMERIC_TEXT_THRESHOLD:
            numeric_text_columns.append(col)
            numeric_converted_data[col] = converted

    categorical_columns = [
        col for col in text_df.columns
        if col not in date_columns
        and col not in numeric_text_columns
        and not df[col].isna().all()
    ]

    numeric_columns = list(numeric_df.columns) + numeric_text_columns
    column_profiles = []
    for col in df.columns:
        if df[col].isna().all():
            detected = "Empty"
        elif col in numeric_columns:
            detected = "Numerical"
        elif col in date_columns or pd.api.types.is_datetime64_any_dtype(df[col]):
            detected = "Date"
        elif col in categorical_columns or pd.api.types.is_bool_dtype(df[col]):
            detected = "Categorical"
        else:
            detected = "Other"

        samples = df[col].dropna().astype(str).drop_duplicates().head(3).tolist()
        column_profiles.append({
            "Column": col,
            "Detected Type": detected,
            "Data Type": str(df[col].dtype),
            "Missing": int(df[col].isna().sum()),
            "Missing Percentage": round(float(df[col].isna().mean() * 100), 2),
            "Unique": int(df[col].nunique(dropna=True)),
            "Sample Values": samples,
        })

    profile_df = pd.DataFrame(column_profiles)
    result = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "numeric_columns": numeric_columns,
        "numeric_text_columns": numeric_text_columns,
        "numeric_converted_data": numeric_converted_data,
        "categorical_columns": categorical_columns,
        "date_columns": date_columns,
        "column_profile": profile_df,
        "missing_values": df.isna().sum(),
        "duplicate_rows": int(df.duplicated().sum()),
    }

    if verbose:
        print("DATASET OVERVIEW")
        print(f"Rows: {result['rows']:,} | Columns: {result['columns']:,}")
        print("\nCOLUMN PROFILE")
        print(profile_df.to_string(index=False))
        print(f"\nDuplicate rows: {result['duplicate_rows']:,}")
        print("\nNUMERICAL SUMMARY")
        if numeric_columns:
            working = df.copy()
            for col, values in numeric_converted_data.items():
                working[col] = values
            print(working[numeric_columns].describe().T)
        else:
            print("No numerical columns detected.")
    return result


def build_numerical_dataframe(df, profile_data=None):
    """Return numeric columns including numeric-looking text columns."""
    result = df.select_dtypes(include="number").copy()
    if profile_data:
        for col, values in profile_data.get("numeric_converted_data", {}).items():
            result[col] = values
    return result
