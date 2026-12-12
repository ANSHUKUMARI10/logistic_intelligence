# # import os
# # import io
# # import contextlib
# # from pathlib import Path

# # import pandas as pd
# # import plotly.express as px
# # import streamlit as st
# # from dotenv import load_dotenv

# # from data_loader import load_dataset
# # from dataset_profiler import profile_dataset

# # load_dotenv()

# # st.set_page_config(
# #     page_title="Logistics Intelligence",
# #     page_icon="📊",
# #     layout="wide",
# # )

# # st.title("📊 Logistics Intelligence")
# # st.caption("AI-assisted logistics data analytics and decision support platform")

# # # ---------- Data sources ----------
# # st.sidebar.header("Data source")
# # source = st.sidebar.radio(
# #     "Choose how to load data",
# #     ["Upload CSV / Excel", "Connect to MySQL"],
# # )

# # df = None
# # dataset_label = ""

# # if source == "Upload CSV / Excel":
# #     uploaded_file = st.sidebar.file_uploader(
# #         "Upload a dataset",
# #         type=["csv", "xlsx", "xls"],
# #     )
# #     if uploaded_file is not None:
# #         try:
# #             # Use the existing loader without changing its implementation.
# #             suffix = Path(uploaded_file.name).suffix.lower()
# #             with open(uploaded_file.name, "wb") as temp_file:
# #                 temp_file.write(uploaded_file.getbuffer())
# #             try:
# #                 df = load_dataset(uploaded_file.name)
# #             finally:
# #                 Path(uploaded_file.name).unlink(missing_ok=True)
# #             dataset_label = uploaded_file.name
# #         except Exception as exc:
# #             st.error(f"Could not load the uploaded file: {exc}")

# # else:
# #     st.sidebar.write("Credentials are read from your local `.env` file.")
# #     if st.sidebar.button("Connect to MySQL", type="primary"):
# #         try:
# #             import mysql.connector

# #             required = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]
# #             missing = [key for key in required if not os.getenv(key)]
# #             if missing:
# #                 st.error(
# #                     "Missing settings in .env: " + ", ".join(missing)
# #                     + ". Add these locally; do not upload your .env file."
# #                 )
# #             else:
# #                 connection = mysql.connector.connect(
# #                     host=os.getenv("DB_HOST"),
# #                     user=os.getenv("DB_USER"),
# #                     password=os.getenv("DB_PASSWORD"),
# #                     database=os.getenv("DB_NAME"),
# #                     connection_timeout=10,
# #                 )
# #                 cursor = connection.cursor()
# #                 cursor.execute("SHOW TABLES")
# #                 tables = [row[0] for row in cursor.fetchall()]
# #                 cursor.close()
# #                 connection.close()
# #                 st.session_state["mysql_tables"] = tables
# #                 st.session_state["mysql_connected"] = True
# #                 st.sidebar.success("MySQL connection successful.")
# #         except Exception as exc:
# #             st.session_state["mysql_connected"] = False
# #             st.error(f"MySQL connection failed: {exc}")

# #     if st.session_state.get("mysql_connected"):
# #         tables = st.session_state.get("mysql_tables", [])
# #         if tables:
# #             selected_table = st.sidebar.selectbox("Choose a table", tables)
# #             if st.sidebar.button("Load selected table"):
# #                 try:
# #                     import mysql.connector

# #                     connection = mysql.connector.connect(
# #                         host=os.getenv("DB_HOST"),
# #                         user=os.getenv("DB_USER"),
# #                         password=os.getenv("DB_PASSWORD"),
# #                         database=os.getenv("DB_NAME"),
# #                         connection_timeout=10,
# #                     )
# #                     # Table name is selected from SHOW TABLES, then quoted safely.
# #                     safe_table = selected_table.replace("`", "``")
# #                     df = pd.read_sql(
# #                         f"SELECT * FROM `{safe_table}`",
# #                         connection,
# #                     )
# #                     connection.close()
# #                     st.session_state["loaded_mysql_df"] = df
# #                     st.session_state["loaded_mysql_label"] = selected_table
# #                 except Exception as exc:
# #                     st.error(f"Could not load table: {exc}")

# #         if "loaded_mysql_df" in st.session_state:
# #             df = st.session_state["loaded_mysql_df"]
# #             dataset_label = f"MySQL table: {st.session_state['loaded_mysql_label']}"

# # # Keep the selected MySQL DataFrame available after Streamlit reruns.
# # if source == "Connect to MySQL" and df is None and "loaded_mysql_df" in st.session_state:
# #     df = st.session_state["loaded_mysql_df"]
# #     dataset_label = f"MySQL table: {st.session_state.get('loaded_mysql_label', '')}"

# # if df is None:
# #     st.info("Upload a CSV/Excel file or connect to MySQL to begin.")
# #     st.markdown(
# #         """
# #         **What this dashboard provides**
# #         - Dataset overview and quality checks
# #         - Automatic numerical and categorical analysis
# #         - Interactive charts and filters
# #         - CSV export of the currently loaded dataset
# #         """
# #     )
# #     st.stop()

# # if df.empty:
# #     st.warning("The selected dataset contains no rows.")
# #     st.stop()

# # # ---------- Dataset overview ----------
# # st.subheader(f"Dataset: {dataset_label}")
# # c1, c2, c3, c4 = st.columns(4)
# # c1.metric("Rows", f"{df.shape[0]:,}")
# # c2.metric("Columns", f"{df.shape[1]:,}")
# # c3.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")
# # c4.metric("Duplicate rows", f"{int(df.duplicated().sum()):,}")

# # overview_tab, profile_tab, numerical_tab, category_tab, explore_tab = st.tabs(
# #     ["Overview", "Data Profile", "Numerical Analysis", "Category Analysis", "Explore & Export"]
# # )

# # with overview_tab:
# #     st.markdown("#### Data preview")
# #     st.dataframe(df.head(100), use_container_width=True)
# #     st.markdown("#### Column information")
# #     info = pd.DataFrame({
# #         "Column": df.columns.astype(str),
# #         "Data type": [str(dtype) for dtype in df.dtypes],
# #         "Missing values": df.isna().sum().values,
# #         "Unique values": df.nunique(dropna=True).values,
# #     })
# #     st.dataframe(info, use_container_width=True)

# # with profile_tab:
# #     st.markdown("#### Existing dataset profiler")
# #     # Your profile_dataset() prints its report and returns numeric-text columns.
# #     report_buffer = io.StringIO()
# #     try:
# #         with contextlib.redirect_stdout(report_buffer):
# #             numeric_text_data = profile_dataset(df.copy())
# #         report = report_buffer.getvalue()
# #         st.code(report if report.strip() else "Profiler completed.")
# #         st.success(
# #             f"Profiler completed. Detected {len(numeric_text_data or {})} "
# #             "numeric-text column(s)."
# #         )
# #     except Exception as exc:
# #         numeric_text_data = {}
# #         st.error(f"The existing profiler could not process this dataset: {exc}")

# #     missing = df.isna().sum().sort_values(ascending=False)
# #     missing = missing[missing > 0]
# #     if not missing.empty:
# #         st.markdown("#### Missing values by column")
# #         missing_df = missing.rename("Missing values").reset_index()
# #         missing_df.columns = ["Column", "Missing values"]
# #         st.plotly_chart(
# #             px.bar(missing_df, x="Column", y="Missing values",
# #                    title="Missing values by column"),
# #             use_container_width=True,
# #         )
# #     else:
# #         st.success("No missing values detected.")

# # with numerical_tab:
# #     numeric_df = df.select_dtypes(include="number").copy()
# #     # Include numeric-like text columns identified by the existing profiler.
# #     try:
# #         for col, values in (numeric_text_data or {}).items():
# #             if col not in numeric_df.columns:
# #                 numeric_df[col] = pd.to_numeric(values, errors="coerce")
# #     except Exception:
# #         pass

# #     if numeric_df.empty:
# #         st.info("No numerical columns were detected in this dataset.")
# #     else:
# #         st.markdown("#### Descriptive statistics")
# #         st.dataframe(numeric_df.describe().T, use_container_width=True)

# #         chosen_numeric = st.selectbox(
# #             "Choose a numerical column",
# #             list(numeric_df.columns),
# #             key="numeric_column",
# #         )
# #         chart_col1, chart_col2 = st.columns(2)
# #         with chart_col1:
# #             st.plotly_chart(
# #                 px.histogram(
# #                     numeric_df,
# #                     x=chosen_numeric,
# #                     title=f"Distribution of {chosen_numeric}",
# #                     marginal="box",
# #                 ),
# #                 use_container_width=True,
# #             )
# #         with chart_col2:
# #             st.plotly_chart(
# #                 px.box(
# #                     numeric_df,
# #                     y=chosen_numeric,
# #                     title=f"Outlier view: {chosen_numeric}",
# #                 ),
# #                 use_container_width=True,
# #             )

# #         if len(numeric_df.columns) > 1:
# #             st.markdown("#### Correlation matrix")
# #             corr = numeric_df.corr(numeric_only=True)
# #             st.plotly_chart(
# #                 px.imshow(corr, text_auto=".2f", aspect="auto",
# #                           title="Numerical correlation"),
# #                 use_container_width=True,
# #             )

# # with category_tab:
# #     categorical_cols = df.select_dtypes(
# #         include=["object", "string", "category", "bool"]
# #     ).columns.tolist()
# #     # Exclude columns that the profiler identified as numeric-like.
# #     try:
# #         categorical_cols = [
# #             col for col in categorical_cols
# #             if col not in (numeric_text_data or {})
# #         ]
# #     except Exception:
# #         pass

# #     if not categorical_cols:
# #         st.info("No categorical columns were detected.")
# #     else:
# #         category_col = st.selectbox(
# #             "Choose a category column",
# #             categorical_cols,
# #             key="category_column",
# #         )
# #         counts = df[category_col].fillna("Missing").astype(str).value_counts().head(20)
# #         counts_df = counts.rename_axis("Category").reset_index(name="Records")
# #         left, right = st.columns(2)
# #         with left:
# #             st.plotly_chart(
# #                 px.bar(counts_df, x="Category", y="Records",
# #                        title=f"Top categories in {category_col}"),
# #                 use_container_width=True,
# #             )
# #         with right:
# #             st.plotly_chart(
# #                 px.pie(counts_df, names="Category", values="Records",
# #                        title=f"Category share: {category_col}"),
# #                 use_container_width=True,
# #             )

# #         numeric_options = numeric_df.columns.tolist() if "numeric_df" in locals() else (
# #             df.select_dtypes(include="number").columns.tolist()
# #         )
# #         if numeric_options:
# #             measure_col = st.selectbox(
# #                 "Optional: compare a numerical measure",
# #                 ["(No measure)"] + numeric_options,
# #             )
# #             if measure_col != "(No measure)":
# #                 grouped = (
# #                     df.assign(**{measure_col: pd.to_numeric(df[measure_col], errors="coerce")})
# #                     .groupby(category_col, dropna=False)[measure_col]
# #                     .agg(["count", "mean", "sum", "min", "max"])
# #                     .sort_values("count", ascending=False)
# #                     .head(30)
# #                 )
# #                 st.dataframe(grouped, use_container_width=True)

# # with explore_tab:
# #     st.markdown("#### Filter records")
# #     filter_col = st.selectbox("Filter by column", ["(No filter)"] + df.columns.astype(str).tolist())
# #     filtered = df.copy()
# #     if filter_col != "(No filter)":
# #         options = filtered[filter_col].dropna().astype(str).unique().tolist()
# #         selected_values = st.multiselect(
# #             "Keep values",
# #             options[:500],
# #             default=options[:min(10, len(options))],
# #         )
# #         if selected_values:
# #             filtered = filtered[filtered[filter_col].astype(str).isin(selected_values)]
# #     st.write(f"Showing {len(filtered):,} of {len(df):,} records")
# #     st.dataframe(filtered, use_container_width=True, height=400)

# #     csv_bytes = filtered.to_csv(index=False).encode("utf-8")
# #     st.download_button(
# #         "Download filtered data as CSV",
# #         data=csv_bytes,
# #         file_name="logistics_intelligence_export.csv",
# #         mime="text/csv",
# #     )

# # st.caption(
# #     "Analytics are calculated from the loaded dataset. "
# #     "The legacy analysis.py is a standalone script with interactive input and "
# #     "database side effects, so it is not imported by this dashboard."
# # )
# # ///////////////////////////////////////////////////////////////////////////////////////////////////////////
# import os
# import io
# import contextlib
# from pathlib import Path

# import pandas as pd
# import plotly.express as px
# import streamlit as st
# from dotenv import load_dotenv

# from data_loader import load_dataset
# from dataset_profiler import profile_dataset
# from query_engine import answer_question

# load_dotenv()

# st.set_page_config(
#     page_title="Logistics Intelligence",
#     page_icon="📊",
#     layout="wide",
# )

# st.title("📊 Logistics Intelligence")
# st.caption("AI-assisted logistics data analytics and decision support platform")

# # ---------- Data sources ----------
# st.sidebar.header("Data source")
# source = st.sidebar.radio(
#     "Choose how to load data",
#     ["Upload CSV / Excel", "Connect to MySQL"],
# )

# df = None
# dataset_label = ""

# if source == "Upload CSV / Excel":
#     uploaded_file = st.sidebar.file_uploader(
#         "Upload a dataset",
#         type=["csv", "xlsx", "xls"],
#     )
#     if uploaded_file is not None:
#         try:
#             suffix = Path(uploaded_file.name).suffix.lower()
#             temp_path = Path(f"_uploaded_dataset{suffix}")
#             try:
#                 temp_path.write_bytes(uploaded_file.getbuffer())
#                 df = load_dataset(temp_path)
#             finally:
#                 temp_path.unlink(missing_ok=True)
#             dataset_label = uploaded_file.name
#         except Exception as exc:
#             st.error(f"Could not load the uploaded file: {exc}")

# else:
#     st.sidebar.write("Credentials are read from your local `.env` file.")
#     if st.sidebar.button("Connect to MySQL", type="primary"):
#         try:
#             import mysql.connector

#             required = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]
#             missing = [key for key in required if not os.getenv(key)]
#             if missing:
#                 st.error(
#                     "Missing settings in .env: " + ", ".join(missing)
#                     + ". Add these locally; do not upload your .env file."
#                 )
#             else:
#                 connection = mysql.connector.connect(
#                     host=os.getenv("DB_HOST"),
#                     user=os.getenv("DB_USER"),
#                     password=os.getenv("DB_PASSWORD"),
#                     database=os.getenv("DB_NAME"),
#                     connection_timeout=10,
#                 )
#                 cursor = connection.cursor()
#                 cursor.execute("SHOW TABLES")
#                 tables = [row[0] for row in cursor.fetchall()]
#                 cursor.close()
#                 connection.close()
#                 st.session_state["mysql_tables"] = tables
#                 st.session_state["mysql_connected"] = True
#                 st.sidebar.success("MySQL connection successful.")
#         except Exception as exc:
#             st.session_state["mysql_connected"] = False
#             st.error(f"MySQL connection failed: {exc}")

#     if st.session_state.get("mysql_connected"):
#         tables = st.session_state.get("mysql_tables", [])
#         if tables:
#             selected_table = st.sidebar.selectbox("Choose a table", tables)
#             if st.sidebar.button("Load selected table"):
#                 try:
#                     import mysql.connector

#                     connection = mysql.connector.connect(
#                         host=os.getenv("DB_HOST"),
#                         user=os.getenv("DB_USER"),
#                         password=os.getenv("DB_PASSWORD"),
#                         database=os.getenv("DB_NAME"),
#                         connection_timeout=10,
#                     )
#                     safe_table = selected_table.replace("`", "``")
#                     df = pd.read_sql(
#                         f"SELECT * FROM `{safe_table}`",
#                         connection,
#                     )
#                     connection.close()
#                     st.session_state["loaded_mysql_df"] = df
#                     st.session_state["loaded_mysql_label"] = selected_table
#                 except Exception as exc:
#                     st.error(f"Could not load table: {exc}")

#     if "loaded_mysql_df" in st.session_state:
#         df = st.session_state["loaded_mysql_df"]
#         dataset_label = f"MySQL table: {st.session_state.get('loaded_mysql_label', '')}"

# if source == "Connect to MySQL" and df is None and "loaded_mysql_df" in st.session_state:
#     df = st.session_state["loaded_mysql_df"]
#     dataset_label = f"MySQL table: {st.session_state.get('loaded_mysql_label', '')}"

# if df is None:
#     st.info("Upload a CSV/Excel file or connect to MySQL to begin.")
#     st.markdown(
#         """
#         **What this dashboard provides**
#         - Dataset overview and quality checks
#         - Automatic numerical and categorical analysis
#         - Ask questions in plain English
#         - Interactive charts, filters, and CSV export
#         """
#     )
#     st.stop()

# if df.empty:
#     st.warning("The selected dataset contains no rows.")
#     st.stop()

# # Keep a stable copy for the question assistant.
# df = df.copy()
# st.session_state["active_dataset"] = df
# st.session_state["active_dataset_label"] = dataset_label

# # ---------- Dataset overview ----------
# st.subheader(f"Dataset: {dataset_label}")
# c1, c2, c3, c4 = st.columns(4)
# c1.metric("Rows", f"{df.shape[0]:,}")
# c2.metric("Columns", f"{df.shape[1]:,}")
# c3.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")
# c4.metric("Duplicate rows", f"{int(df.duplicated().sum()):,}")

# overview_tab, assistant_tab, profile_tab, numerical_tab, category_tab, explore_tab = st.tabs(
#     ["Overview", "Ask your data", "Data Profile", "Numerical Analysis", "Category Analysis", "Explore & Export"]
# )

# with overview_tab:
#     st.markdown("#### Data preview")
#     st.dataframe(df.head(100), use_container_width=True)
#     st.markdown("#### Column information")
#     info = pd.DataFrame({
#         "Column": df.columns.astype(str),
#         "Data type": [str(dtype) for dtype in df.dtypes],
#         "Missing values": df.isna().sum().values,
#         "Unique values": df.nunique(dropna=True).values,
#     })
#     st.dataframe(info, use_container_width=True)

# with assistant_tab:
#     st.markdown("#### Ask questions about your dataset")
#     st.write(
#         "Ask in plain English. The assistant interprets your question, "
#         "then Python calculates the result from the loaded data."
#     )
#     api_available = bool(os.getenv("GEMINI_API_KEY"))
#     if api_available:
#         st.caption("Gemini is connected through your local .env file.")
#     else:
#         st.info(
#             "Gemini API key not found. Add GEMINI_API_KEY to your local .env "
#             "file to enable natural-language question understanding."
#         )

#     with st.expander("Example questions"):
#         st.markdown(
#             """
#             - How many records are in each status?
#             - Show records where fuel used is greater than 100.
#             - Which location has the highest average fuel consumption?
#             - Calculate the average maintenance cost by vehicle type.
#             - Show the top 5 states by total transportation cost.
#             - Filter records for Delhi.
#             """
#         )

#     question = st.text_area(
#         "Your question",
#         placeholder="e.g. Which location has the highest total fuel consumption?",
#         height=90,
#         key="dataset_question",
#     )
#     if st.button("Ask question", type="primary", key="ask_dataset_question"):
#         if not question.strip():
#             st.warning("Enter a question first.")
#         else:
#             with st.spinner("Understanding your question and analysing the data..."):
#                 try:
#                     result = answer_question(df, question.strip())
#                     st.session_state["last_question_result"] = result
#                     st.session_state["last_question_text"] = question.strip()
#                 except Exception as exc:
#                     st.session_state.pop("last_question_result", None)
#                     st.error(f"Could not answer that question: {exc}")

#     result = st.session_state.get("last_question_result")
#     if result:
#         st.markdown("#### Answer")
#         st.write(result["answer"])
#         if result.get("note"):
#             st.caption(result["note"])
#         result_df = result.get("data")
#         if isinstance(result_df, pd.DataFrame):
#             st.markdown("#### Result")
#             st.dataframe(result_df, use_container_width=True)
#             st.download_button(
#                 "Download answer as CSV",
#                 data=result_df.to_csv(index=False).encode("utf-8"),
#                 file_name="logistics_intelligence_answer.csv",
#                 mime="text/csv",
#                 key="download_question_result",
#             )
#         if result.get("chart"):
#             st.plotly_chart(result["chart"], use_container_width=True)

# with profile_tab:
#     st.markdown("#### Existing dataset profiler")
#     report_buffer = io.StringIO()
#     try:
#         with contextlib.redirect_stdout(report_buffer):
#             numeric_text_data = profile_dataset(df.copy())
#         report = report_buffer.getvalue()
#         st.code(report if report.strip() else "Profiler completed.")
#         st.success(
#             f"Profiler completed. Detected {len(numeric_text_data or {})} "
#             "numeric-text column(s)."
#         )
#     except Exception as exc:
#         numeric_text_data = {}
#         st.error(f"The existing profiler could not process this dataset: {exc}")

#     missing = df.isna().sum().sort_values(ascending=False)
#     missing = missing[missing > 0]
#     if not missing.empty:
#         st.markdown("#### Missing values by column")
#         missing_df = missing.rename("Missing values").reset_index()
#         missing_df.columns = ["Column", "Missing values"]
#         st.plotly_chart(
#             px.bar(missing_df, x="Column", y="Missing values",
#                    title="Missing values by column"),
#             use_container_width=True,
#         )
#     else:
#         st.success("No missing values detected.")

# with numerical_tab:
#     numeric_df = df.select_dtypes(include="number").copy()
#     try:
#         for col, values in (numeric_text_data or {}).items():
#             if col not in numeric_df.columns:
#                 numeric_df[col] = pd.to_numeric(values, errors="coerce")
#     except Exception:
#         pass

#     if numeric_df.empty:
#         st.info("No numerical columns were detected in this dataset.")
#     else:
#         st.markdown("#### Descriptive statistics")
#         st.dataframe(numeric_df.describe().T, use_container_width=True)
#         chosen_numeric = st.selectbox(
#             "Choose a numerical column",
#             list(numeric_df.columns),
#             key="numeric_column",
#         )
#         chart_col1, chart_col2 = st.columns(2)
#         with chart_col1:
#             st.plotly_chart(
#                 px.histogram(
#                     numeric_df,
#                     x=chosen_numeric,
#                     title=f"Distribution of {chosen_numeric}",
#                     marginal="box",
#                 ),
#                 use_container_width=True,
#             )
#         with chart_col2:
#             st.plotly_chart(
#                 px.box(
#                     numeric_df,
#                     y=chosen_numeric,
#                     title=f"Outlier view: {chosen_numeric}",
#                 ),
#                 use_container_width=True,
#             )

#         if len(numeric_df.columns) > 1:
#             st.markdown("#### Correlation matrix")
#             corr = numeric_df.corr(numeric_only=True)
#             st.plotly_chart(
#                 px.imshow(corr, text_auto=".2f", aspect="auto",
#                           title="Numerical correlation"),
#                 use_container_width=True,
#             )

# with category_tab:
#     categorical_cols = df.select_dtypes(
#         include=["object", "string", "category", "bool"]
#     ).columns.tolist()
#     try:
#         categorical_cols = [
#             col for col in categorical_cols
#             if col not in (numeric_text_data or {})
#         ]
#     except Exception:
#         pass

#     if not categorical_cols:
#         st.info("No categorical columns were detected.")
#     else:
#         category_col = st.selectbox(
#             "Choose a category column",
#             categorical_cols,
#             key="category_column",
#         )
#         counts = df[category_col].fillna("Missing").astype(str).value_counts().head(20)
#         counts_df = counts.rename_axis("Category").reset_index(name="Records")
#         left, right = st.columns(2)
#         with left:
#             st.plotly_chart(
#                 px.bar(counts_df, x="Category", y="Records",
#                        title=f"Top categories in {category_col}"),
#                 use_container_width=True,
#             )
#         with right:
#             st.plotly_chart(
#                 px.pie(counts_df, names="Category", values="Records",
#                        title=f"Category share: {category_col}"),
#                 use_container_width=True,
#             )

#         numeric_options = df.select_dtypes(include="number").columns.tolist()
#         if numeric_options:
#             measure_col = st.selectbox(
#                 "Optional: compare a numerical measure",
#                 ["(No measure)"] + numeric_options,
#             )
#             if measure_col != "(No measure)":
#                 grouped = (
#                     df.groupby(category_col, dropna=False)[measure_col]
#                     .agg(["count", "mean", "sum", "min", "max"])
#                     .sort_values("count", ascending=False)
#                     .head(30)
#                 )
#                 st.dataframe(grouped, use_container_width=True)

# with explore_tab:
#     st.markdown("#### Filter records")
#     filter_col = st.selectbox(
#         "Filter by column",
#         ["(No filter)"] + df.columns.astype(str).tolist(),
#     )
#     filtered = df.copy()
#     if filter_col != "(No filter)":
#         options = filtered[filter_col].dropna().astype(str).unique().tolist()
#         selected_values = st.multiselect(
#             "Keep values",
#             options[:500],
#             default=options[:min(10, len(options))],
#         )
#         if selected_values:
#             filtered = filtered[filtered[filter_col].astype(str).isin(selected_values)]
#     st.write(f"Showing {len(filtered):,} of {len(df):,} records")
#     st.dataframe(filtered, use_container_width=True, height=400)
#     csv_bytes = filtered.to_csv(index=False).encode("utf-8")
#     st.download_button(
#         "Download filtered data as CSV",
#         data=csv_bytes,
#         file_name="logistics_intelligence_export.csv",
#         mime="text/csv",
#     )

# st.caption(
#     "Results are calculated from the loaded dataset. Gemini is used for question "
#     "interpretation; it does not execute code or invent dataset values."
# )
# ///////////////////////////////////////////////////////////////////////////////////////////////////////

import os
import io
import contextlib
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv

from data_loader import load_dataset
from dataset_profiler import profile_dataset
from query_engine import answer_question

load_dotenv()

st.set_page_config(
    page_title="Logistics Intelligence",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Logistics Intelligence")
st.caption("AI-assisted logistics data analytics and decision support platform")

# ---------- Data sources ----------
st.sidebar.header("Data source")
source = st.sidebar.radio(
    "Choose how to load data",
    ["Upload CSV / Excel", "Connect to MySQL"],
)

df = None
dataset_label = ""

if source == "Upload CSV / Excel":
    uploaded_file = st.sidebar.file_uploader(
        "Upload a dataset",
        type=["csv", "xlsx", "xls"],
    )
    if uploaded_file is not None:
        try:
            suffix = Path(uploaded_file.name).suffix.lower()
            temp_path = Path(f"_uploaded_dataset{suffix}")
            try:
                temp_path.write_bytes(uploaded_file.getbuffer())
                df = load_dataset(temp_path)
            finally:
                temp_path.unlink(missing_ok=True)
            dataset_label = uploaded_file.name
        except Exception as exc:
            st.error(f"Could not load the uploaded file: {exc}")

else:
    st.sidebar.write("Credentials are read from your local `.env` file.")
    if st.sidebar.button("Connect to MySQL", type="primary"):
        try:
            import mysql.connector

            required = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]
            missing = [key for key in required if not os.getenv(key)]
            if missing:
                st.error(
                    "Missing settings in .env: " + ", ".join(missing)
                    + ". Add these locally; do not upload your .env file."
                )
            else:
                connection = mysql.connector.connect(
                    host=os.getenv("DB_HOST"),
                    user=os.getenv("DB_USER"),
                    password=os.getenv("DB_PASSWORD"),
                    database=os.getenv("DB_NAME"),
                    connection_timeout=10,
                )
                cursor = connection.cursor()
                cursor.execute("SHOW TABLES")
                tables = [row[0] for row in cursor.fetchall()]
                cursor.close()
                connection.close()
                st.session_state["mysql_tables"] = tables
                st.session_state["mysql_connected"] = True
                st.sidebar.success("MySQL connection successful.")
        except Exception as exc:
            st.session_state["mysql_connected"] = False
            st.error(f"MySQL connection failed: {exc}")

    if st.session_state.get("mysql_connected"):
        tables = st.session_state.get("mysql_tables", [])
        if tables:
            selected_table = st.sidebar.selectbox("Choose a table", tables)
            if st.sidebar.button("Load selected table"):
                try:
                    import mysql.connector

                    connection = mysql.connector.connect(
                        host=os.getenv("DB_HOST"),
                        user=os.getenv("DB_USER"),
                        password=os.getenv("DB_PASSWORD"),
                        database=os.getenv("DB_NAME"),
                        connection_timeout=10,
                    )
                    safe_table = selected_table.replace("`", "``")
                    df = pd.read_sql(
                        f"SELECT * FROM `{safe_table}`",
                        connection,
                    )
                    connection.close()
                    st.session_state["loaded_mysql_df"] = df
                    st.session_state["loaded_mysql_label"] = selected_table
                except Exception as exc:
                    st.error(f"Could not load table: {exc}")

    if "loaded_mysql_df" in st.session_state:
        df = st.session_state["loaded_mysql_df"]
        dataset_label = f"MySQL table: {st.session_state.get('loaded_mysql_label', '')}"

if source == "Connect to MySQL" and df is None and "loaded_mysql_df" in st.session_state:
    df = st.session_state["loaded_mysql_df"]
    dataset_label = f"MySQL table: {st.session_state.get('loaded_mysql_label', '')}"

if df is None:
    st.info("Upload a CSV/Excel file or connect to MySQL to begin.")
    st.markdown(
        """
        **What this dashboard provides**
        - Dataset overview and quality checks
        - Automatic numerical and categorical analysis
        - Ask questions in plain English
        - Interactive charts, filters, and CSV export
        """
    )
    st.stop()

if df.empty:
    st.warning("The selected dataset contains no rows.")
    st.stop()

# Keep a stable copy for the question assistant.
df = df.copy()
st.session_state["active_dataset"] = df
st.session_state["active_dataset_label"] = dataset_label

# Build the reusable schema once for this loaded dataset.
# The detailed report is displayed in the Data Profile tab below.
try:
    profile_data = profile_dataset(df.copy(), verbose=False)
    numeric_text_data = profile_data.get("numeric_converted_data", {})
except Exception:
    profile_data = {}
    numeric_text_data = {}

# ---------- Dataset overview ----------
st.subheader(f"Dataset: {dataset_label}")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Rows", f"{df.shape[0]:,}")
c2.metric("Columns", f"{df.shape[1]:,}")
c3.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")
c4.metric("Duplicate rows", f"{int(df.duplicated().sum()):,}")

overview_tab, assistant_tab, profile_tab, numerical_tab, category_tab, explore_tab = st.tabs(
    ["Overview", "Ask your data", "Data Profile", "Numerical Analysis", "Category Analysis", "Explore & Export"]
)

with overview_tab:
    st.markdown("#### Data preview")
    st.dataframe(df.head(100), use_container_width=True)
    st.markdown("#### Column information")
    info = pd.DataFrame({
        "Column": df.columns.astype(str),
        "Data type": [str(dtype) for dtype in df.dtypes],
        "Missing values": df.isna().sum().values,
        "Unique values": df.nunique(dropna=True).values,
    })
    st.dataframe(info, use_container_width=True)

with assistant_tab:
    st.markdown("#### Ask questions about your dataset")
    st.write(
        "Ask in plain English. The assistant interprets your question, "
        "then Python calculates the result from the loaded data."
    )
    api_available = bool(os.getenv("GEMINI_API_KEY"))
    if api_available:
        st.caption("Gemini is connected through your local .env file.")
    else:
        st.info(
            "Gemini API key not found. Add GEMINI_API_KEY to your local .env "
            "file to enable natural-language question understanding."
        )

    with st.expander("Example questions"):
        st.markdown(
            """
            - How many records are in each status?
            - Show records where fuel used is greater than 100.
            - Which location has the highest average fuel consumption?
            - Calculate the average maintenance cost by vehicle type.
            - Show the top 5 states by total transportation cost.
            - Filter records for Delhi.
            """
        )

    question = st.text_area(
        "Your question",
        placeholder="e.g. Which location has the highest total fuel consumption?",
        height=90,
        key="dataset_question",
    )
    if st.button("Ask question", type="primary", key="ask_dataset_question"):
        if not question.strip():
            st.warning("Enter a question first.")
        else:
            with st.spinner("Understanding your question and analysing the data..."):
                try:
                    result = answer_question(df, question.strip())
                    st.session_state["last_question_result"] = result
                    st.session_state["last_question_text"] = question.strip()
                except Exception as exc:
                    st.session_state.pop("last_question_result", None)
                    st.error(f"Could not answer that question: {exc}")

    result = st.session_state.get("last_question_result")
    if result:
        st.markdown("#### Answer")
        st.write(result["answer"])
        if result.get("note"):
            st.caption(result["note"])
        result_df = result.get("data")
        if isinstance(result_df, pd.DataFrame):
            st.markdown("#### Result")
            st.dataframe(result_df, use_container_width=True)
            st.download_button(
                "Download answer as CSV",
                data=result_df.to_csv(index=False).encode("utf-8"),
                file_name="logistics_intelligence_answer.csv",
                mime="text/csv",
                key="download_question_result",
            )
        if result.get("chart"):
            st.plotly_chart(result["chart"], use_container_width=True)

with profile_tab:
    st.markdown("#### Dataset profile")
    report_buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(report_buffer):
            profile_data = profile_dataset(df.copy(), verbose=True)
        numeric_text_data = profile_data.get("numeric_converted_data", {})
        st.code(report_buffer.getvalue() or "Profiler completed.")
        st.success(
            f"Profiler completed: "
            f"{len(profile_data.get('numeric_columns', []))} numerical, "
            f"{len(profile_data.get('categorical_columns', []))} categorical, "
            f"and {len(profile_data.get('date_columns', []))} date column(s) detected."
        )
        st.markdown("#### Detected column types")
        st.dataframe(profile_data["column_profile"], use_container_width=True)
    except Exception as exc:
        profile_data = {}
        numeric_text_data = {}
        st.error(f"The dataset profiler could not process this dataset: {exc}")

    missing = df.isna().sum().sort_values(ascending=False)
    missing = missing[missing > 0]
    if not missing.empty:
        st.markdown("#### Missing values by column")
        missing_df = missing.rename("Missing values").reset_index()
        missing_df.columns = ["Column", "Missing values"]
        st.plotly_chart(
            px.bar(missing_df, x="Column", y="Missing values",
                   title="Missing values by column"),
            use_container_width=True,
        )
    else:
        st.success("No missing values detected.")

with numerical_tab:
    numeric_df = df.select_dtypes(include="number").copy()
    try:
        for col, values in (numeric_text_data or {}).items():
            if col not in numeric_df.columns:
                numeric_df[col] = pd.to_numeric(values, errors="coerce")
    except Exception:
        pass

    if numeric_df.empty:
        st.info("No numerical columns were detected in this dataset.")
    else:
        st.markdown("#### Descriptive statistics")
        st.dataframe(numeric_df.describe().T, use_container_width=True)
        chosen_numeric = st.selectbox(
            "Choose a numerical column",
            list(numeric_df.columns),
            key="numeric_column",
        )
        chart_col1, chart_col2 = st.columns(2)
        with chart_col1:
            st.plotly_chart(
                px.histogram(
                    numeric_df,
                    x=chosen_numeric,
                    title=f"Distribution of {chosen_numeric}",
                    marginal="box",
                ),
                use_container_width=True,
            )
        with chart_col2:
            st.plotly_chart(
                px.box(
                    numeric_df,
                    y=chosen_numeric,
                    title=f"Outlier view: {chosen_numeric}",
                ),
                use_container_width=True,
            )

        if len(numeric_df.columns) > 1:
            st.markdown("#### Correlation matrix")
            corr = numeric_df.corr(numeric_only=True)
            st.plotly_chart(
                px.imshow(corr, text_auto=".2f", aspect="auto",
                          title="Numerical correlation"),
                use_container_width=True,
            )

with category_tab:
    categorical_cols = df.select_dtypes(
        include=["object", "string", "category", "bool"]
    ).columns.tolist()
    try:
        categorical_cols = [
            col for col in categorical_cols
            if col not in (numeric_text_data or {})
        ]
    except Exception:
        pass

    if not categorical_cols:
        st.info("No categorical columns were detected.")
    else:
        category_col = st.selectbox(
            "Choose a category column",
            categorical_cols,
            key="category_column",
        )
        counts = df[category_col].fillna("Missing").astype(str).value_counts().head(20)
        counts_df = counts.rename_axis("Category").reset_index(name="Records")
        left, right = st.columns(2)
        with left:
            st.plotly_chart(
                px.bar(counts_df, x="Category", y="Records",
                       title=f"Top categories in {category_col}"),
                use_container_width=True,
            )
        with right:
            st.plotly_chart(
                px.pie(counts_df, names="Category", values="Records",
                       title=f"Category share: {category_col}"),
                use_container_width=True,
            )

        numeric_options = df.select_dtypes(include="number").columns.tolist()
        if numeric_options:
            measure_col = st.selectbox(
                "Optional: compare a numerical measure",
                ["(No measure)"] + numeric_options,
            )
            if measure_col != "(No measure)":
                grouped = (
                    df.groupby(category_col, dropna=False)[measure_col]
                    .agg(["count", "mean", "sum", "min", "max"])
                    .sort_values("count", ascending=False)
                    .head(30)
                )
                st.dataframe(grouped, use_container_width=True)

with explore_tab:
    st.markdown("#### Filter records")
    filter_col = st.selectbox(
        "Filter by column",
        ["(No filter)"] + df.columns.astype(str).tolist(),
    )
    filtered = df.copy()
    if filter_col != "(No filter)":
        options = filtered[filter_col].dropna().astype(str).unique().tolist()
        selected_values = st.multiselect(
            "Keep values",
            options[:500],
            default=options[:min(10, len(options))],
        )
        if selected_values:
            filtered = filtered[filtered[filter_col].astype(str).isin(selected_values)]
    st.write(f"Showing {len(filtered):,} of {len(df):,} records")
    st.dataframe(filtered, use_container_width=True, height=400)
    csv_bytes = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download filtered data as CSV",
        data=csv_bytes,
        file_name="logistics_intelligence_export.csv",
        mime="text/csv",
    )

st.caption(
    "Results are calculated from the loaded dataset. Gemini is used for question "
    "interpretation; it does not execute code or invent dataset values."
)
