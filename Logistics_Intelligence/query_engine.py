# """Safe natural-language query layer for Logistics Intelligence.

# Gemini converts a question into a small JSON query plan. Pandas executes that
# plan locally against the user's DataFrame. The model never executes Python/SQL.
# """
# import json
# import os
# import re

# import pandas as pd
# import plotly.express as px


# def _column_match(name, columns):
#     """Match a model-provided column to a real DataFrame column."""
#     if name in columns:
#         return name
#     cleaned = str(name).strip().lower()
#     exact = [c for c in columns if str(c).strip().lower() == cleaned]
#     if len(exact) == 1:
#         return exact[0]
#     partial = [c for c in columns if cleaned and cleaned in str(c).lower()]
#     if len(partial) == 1:
#         return partial[0]
#     raise ValueError(
#         f"Column '{name}' was not found or is ambiguous. Available columns: "
#         + ", ".join(map(str, columns))
#     )


# def _gemini_plan(df, question):
#     api_key = os.getenv("GEMINI_API_KEY")
#     if not api_key:
#         raise RuntimeError(
#             "Gemini API key is missing. Add GEMINI_API_KEY=... to your .env file."
#         )

#     try:
#         from google import genai
#     except ImportError as exc:
#         raise RuntimeError(
#             "Gemini package is missing. Run: python -m pip install google-genai"
#         ) from exc

#     client = genai.Client(api_key=api_key)
#     schema = []
#     for col in df.columns:
#         sample_values = df[col].dropna().astype(str).head(3).tolist()
#         schema.append({
#             "name": str(col),
#             "dtype": str(df[col].dtype),
#             "sample_values": sample_values,
#         })

#     prompt = f"""
# You convert a user's data question into a safe JSON query plan.
# Return ONLY valid JSON. Do not answer the question and do not invent data.

# Dataset schema:
# {json.dumps(schema, ensure_ascii=False)}

# User question:
# {question}

# Allowed JSON structure:
# {{
#   "operation": "count_rows | preview | filter | group_aggregate | describe | sort",
#   "filters": [
#     {{"column": "real column name", "operator": "equals | contains | greater_than | greater_equal | less_than | less_equal | not_equals", "value": "value"}}
#   ],
#   "group_by": "column name or null",
#   "measure": "numeric column name or null",
#   "aggregation": "sum | mean | median | min | max | count",
#   "sort_by": "column name or null",
#   "ascending": false,
#   "limit": 20,
#   "explanation": "short description of what the user requested"
# }}

# Rules:
# - Use only column names present in the schema.
# - For a simple request to show records, use preview or filter.
# - For "how many" or record count, use count_rows.
# - For "average", use mean; for total use sum.
# - For highest/lowest by a category, use group_aggregate and set group_by and measure.
# - For "top N", set limit to N and sort appropriately.
# - For sorting raw rows, use sort.
# - If the request cannot be represented, return {{"operation":"unsupported","explanation":"brief reason"}}.
# - Do not infer unavailable columns.
# - Filters should reflect only conditions explicitly requested.
# """
#     from google.genai import types

#     response = client.models.generate_content(
#         model="gemini-3.5-flash-lite",
#         contents=prompt,
#         config=types.GenerateContentConfig(
#             response_mime_type="application/json",
#             temperature=0,
#         ),
#     )
#     raw = response.text or ""
#     try:
#         return json.loads(raw)
#     except json.JSONDecodeError:
#         match = re.search(r"\{.*\}", raw, flags=re.S)
#         if not match:
#             raise ValueError("Gemini did not return a valid query plan. Please rephrase.")
#         return json.loads(match.group(0))


# def _apply_filters(df, filters):
#     result = df.copy()
#     for item in filters or []:
#         column = _column_match(item.get("column"), result.columns)
#         operator = item.get("operator")
#         value = item.get("value")
#         series = result[column]

#         if operator in {"greater_than", "greater_equal", "less_than", "less_equal"}:
#             numeric = pd.to_numeric(series, errors="coerce")
#             try:
#                 target = float(value)
#             except (TypeError, ValueError):
#                 raise ValueError(f"'{value}' is not a valid number for {column}.")
#             if operator == "greater_than":
#                 mask = numeric > target
#             elif operator == "greater_equal":
#                 mask = numeric >= target
#             elif operator == "less_than":
#                 mask = numeric < target
#             else:
#                 mask = numeric <= target
#         elif operator == "contains":
#             mask = series.astype("string").str.contains(
#                 str(value), case=False, na=False, regex=False
#             )
#         elif operator == "equals":
#             if pd.api.types.is_numeric_dtype(series):
#                 target_num = pd.to_numeric(pd.Series([value]), errors="coerce").iloc[0]
#                 mask = pd.to_numeric(series, errors="coerce") == target_num
#             else:
#                 mask = series.astype("string").str.casefold() == str(value).casefold()
#         elif operator == "not_equals":
#             if pd.api.types.is_numeric_dtype(series):
#                 target_num = pd.to_numeric(pd.Series([value]), errors="coerce").iloc[0]
#                 mask = pd.to_numeric(series, errors="coerce") != target_num
#             else:
#                 mask = series.astype("string").str.casefold() != str(value).casefold()
#         else:
#             raise ValueError(f"Unsupported filter operator: {operator}")
#         result = result.loc[mask.fillna(False)]
#     return result


# def answer_question(df, question):
#     """Interpret a question with Gemini and execute it locally with Pandas."""
#     if df is None or df.empty:
#         raise ValueError("Load a non-empty dataset first.")
#     plan = _gemini_plan(df, question)
#     operation = plan.get("operation")
#     explanation = plan.get("explanation", "Query completed using the loaded dataset.")

#     if operation == "unsupported":
#         return {
#             "answer": explanation or "I can't translate that question into a supported query yet.",
#             "note": "Try asking for a filter, count, summary, grouping, or sort.",
#             "data": None,
#             "chart": None,
#         }

#     filtered = _apply_filters(df, plan.get("filters", []))

#     if operation == "count_rows":
#         count = len(filtered)
#         return {
#             "answer": f"{explanation} Result: {count:,} record(s).",
#             "note": f"Based on {len(df):,} total row(s); {len(filtered):,} matched the filters.",
#             "data": pd.DataFrame({"Metric": ["Matching records"], "Value": [count]}),
#             "chart": None,
#         }

#     if operation in {"preview", "filter"}:
#         limit = max(1, min(int(plan.get("limit", 100)), 1000))
#         return {
#             "answer": f"{explanation} Found {len(filtered):,} matching record(s).",
#             "note": f"Showing up to {limit:,} rows.",
#             "data": filtered.head(limit),
#             "chart": None,
#         }

#     if operation == "describe":
#         numeric = filtered.select_dtypes(include="number")
#         if numeric.empty:
#             raise ValueError("There are no numeric columns to describe.")
#         return {
#             "answer": explanation,
#             "note": "Descriptive statistics are calculated from the filtered rows.",
#             "data": numeric.describe().T.reset_index(names="Column"),
#             "chart": None,
#         }

#     if operation == "sort":
#         sort_col = _column_match(plan.get("sort_by"), filtered.columns)
#         ascending = bool(plan.get("ascending", False))
#         limit = max(1, min(int(plan.get("limit", 20)), 1000))
#         sorted_df = filtered.sort_values(sort_col, ascending=ascending, na_position="last")
#         return {
#             "answer": f"{explanation} Showing {min(limit, len(sorted_df)):,} row(s).",
#             "note": f"Sorted by {sort_col}.",
#             "data": sorted_df.head(limit),
#             "chart": None,
#         }

#     if operation == "group_aggregate":
#         group_col = _column_match(plan.get("group_by"), filtered.columns)
#         measure = plan.get("measure")
#         aggregation = plan.get("aggregation", "count")
#         if aggregation not in {"sum", "mean", "median", "min", "max", "count"}:
#             raise ValueError(f"Unsupported aggregation: {aggregation}")

#         if aggregation == "count" and not measure:
#             grouped = (
#                 filtered.groupby(group_col, dropna=False)
#                 .size().reset_index(name="count")
#             )
#             value_col = "count"
#         else:
#             measure_col = _column_match(measure, filtered.columns)
#             values = pd.to_numeric(filtered[measure_col], errors="coerce")
#             working = filtered.assign(**{measure_col: values})
#             grouped = (
#                 working.groupby(group_col, dropna=False)[measure_col]
#                 .agg(aggregation).reset_index()
#             )
#             value_col = measure_col

#         ascending = bool(plan.get("ascending", False))
#         grouped = grouped.sort_values(value_col, ascending=ascending, na_position="last")
#         limit = max(1, min(int(plan.get("limit", 20)), 500))
#         grouped = grouped.head(limit)
#         chart = px.bar(
#             grouped,
#             x=group_col,
#             y=value_col,
#             title=f"{aggregation.title()} of {value_col} by {group_col}",
#         )
#         return {
#             "answer": explanation,
#             "note": f"Calculated {aggregation} from {len(filtered):,} matching row(s), grouped by {group_col}.",
#             "data": grouped,
#             "chart": chart,
#         }

#     raise ValueError(
#         f"Gemini returned an unsupported operation: {operation}. "
#         "Try asking for a filter, count, summary, grouping, or sort."
#     )
# /////////////////////////////////////////////////////////////////
"""Safe natural-language query execution for Logistics Intelligence.

Gemini interprets the request and returns a JSON plan. Pandas performs every
calculation locally. Model output is validated before it touches the data.
"""
import json
import os
import re

import pandas as pd
import plotly.express as px

ALLOWED_OPERATIONS = {
    "count_rows", "count_unique", "preview", "filter", "group_aggregate",
    "describe", "sort", "monthly_growth", "clarification", "unsupported",
}
ALLOWED_FILTERS = {
    "equals", "not_equals", "contains", "greater_than", "greater_equal",
    "less_than", "less_equal",
}
ALLOWED_AGGREGATIONS = {"sum", "mean", "median", "min", "max", "count"}


def _column_match(name, columns):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("The query did not specify a valid column.")
    if name in columns:
        return name
    cleaned = name.strip().casefold()
    exact = [c for c in columns if str(c).strip().casefold() == cleaned]
    if len(exact) == 1:
        return exact[0]
    partial = [c for c in columns if cleaned in str(c).casefold()]
    if len(partial) == 1:
        return partial[0]
    raise ValueError(
        f"Column '{name}' was not found or is ambiguous. Available columns: "
        + ", ".join(map(str, columns))
    )


def _schema_for_prompt(df):
    schema = []
    for col in df.columns:
        series = df[col]
        examples = series.dropna().astype(str).drop_duplicates().head(3).tolist()
        schema.append({
            "name": str(col),
            "dtype": str(series.dtype),
            "examples": examples,
            "unique_values": int(series.nunique(dropna=True)),
        })
    return schema


def _gemini_plan(df, question):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Gemini API key is missing. Add GEMINI_API_KEY=... to your local .env file."
        )
    try:
        from google import genai
        from google.genai import types
    except ImportError as exc:
        raise RuntimeError(
            "Gemini package is missing. Run: python -m pip install google-genai"
        ) from exc

    prompt = f"""
You are a data-query planner. Convert the user's question into ONE JSON object.
Do not answer with calculated values. Do not write Python or SQL.
Dataset schema: {json.dumps(_schema_for_prompt(df), ensure_ascii=False)}
User question: {question}

Return this structure:
{{
 "operation":"count_rows | count_unique | preview | filter | group_aggregate | describe | sort | monthly_growth | clarification | unsupported",
 "filters":[{{"column":"exact column name","operator":"equals | not_equals | contains | greater_than | greater_equal | less_than | less_equal","value":"literal value"}}],
 "group_by":null,
 "measure":null,
 "aggregation":"count | sum | mean | median | min | max",
 "unique_column":null,
 "select_columns":[],
 "sort_by":null,
 "ascending":false,
 "limit":100,
 "explanation":"brief description"
}}

Rules:
- Use only exact column names from the schema.
- "how many rows/records" means count_rows.
- "how many unique/distinct X" means count_unique and unique_column=X.
- "show/list/display records" means preview or filter, never count_rows.
- "only show X, Y" means select_columns contains only those columns.
- "average" means mean; "total" means sum.
- "highest/lowest category by a measure" means group_aggregate.
- "top N" sets limit=N and ascending=false for highest, true for lowest.
- Add filters only for conditions explicitly requested. Multiple filters are AND conditions.
- For monthly growth use monthly_growth, measure=the requested numeric field, sort_by=the date field.
- If a necessary column or measure is unclear, return clarification and ask one concise question.
- If the dataset lacks a requested field, return unsupported. Never invent a field.
- Return JSON only.
"""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0,
        ),
    )
    raw = (response.text or "").strip()
    try:
        plan = json.loads(raw)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", raw, flags=re.S)
        if not match:
            raise ValueError("The AI did not return a valid query plan. Please rephrase.")
        plan = json.loads(match.group(0))
    if not isinstance(plan, dict):
        raise ValueError("The AI returned an invalid query plan.")
    return plan


def _validate_plan(df, plan):
    if not isinstance(plan, dict):
        raise ValueError("Invalid query plan: expected a JSON object.")
    operation = plan.get("operation")
    if operation not in ALLOWED_OPERATIONS:
        raise ValueError(f"Unsupported query operation: {operation!r}.")
    if operation in {"clarification", "unsupported"}:
        return plan

    filters = plan.get("filters", [])
    if not isinstance(filters, list):
        raise ValueError("Invalid query plan: filters must be a list.")
    for item in filters:
        if not isinstance(item, dict):
            raise ValueError("Invalid filter format.")
        _column_match(item.get("column"), df.columns)
        if item.get("operator") not in ALLOWED_FILTERS:
            raise ValueError(f"Unsupported filter operator: {item.get('operator')!r}.")

    select_columns = plan.get("select_columns") or []
    if not isinstance(select_columns, list):
        raise ValueError("Invalid select_columns format.")
    for col in select_columns:
        _column_match(col, df.columns)

    if operation == "group_aggregate":
        _column_match(plan.get("group_by"), df.columns)
        aggregation = plan.get("aggregation", "count")
        if aggregation not in ALLOWED_AGGREGATIONS:
            raise ValueError(f"Unsupported aggregation: {aggregation!r}.")
        if aggregation != "count" or plan.get("measure"):
            _column_match(plan.get("measure"), df.columns)

    if operation == "count_unique":
        _column_match(plan.get("unique_column"), df.columns)

    if operation == "sort":
        _column_match(plan.get("sort_by"), df.columns)

    if operation == "monthly_growth":
        _column_match(plan.get("sort_by"), df.columns)
        _column_match(plan.get("measure"), df.columns)

    return plan


def _apply_filters(df, filters):
    result = df.copy()
    for item in filters or []:
        col = _column_match(item["column"], result.columns)
        op, value = item["operator"], item.get("value")
        series = result[col]
        if op in {"greater_than", "greater_equal", "less_than", "less_equal"}:
            numeric = pd.to_numeric(series, errors="coerce")
            try:
                target = float(value)
            except (TypeError, ValueError):
                raise ValueError(f"'{value}' is not a valid number for {col}.")
            mask = {
                "greater_than": numeric > target,
                "greater_equal": numeric >= target,
                "less_than": numeric < target,
                "less_equal": numeric <= target,
            }[op]
        elif op == "contains":
            mask = series.astype("string").str.contains(
                str(value), case=False, na=False, regex=False
            )
        else:
            if pd.api.types.is_numeric_dtype(series):
                target = pd.to_numeric(pd.Series([value]), errors="coerce").iloc[0]
                numeric = pd.to_numeric(series, errors="coerce")
                mask = numeric == target if op == "equals" else numeric != target
            else:
                left = series.astype("string").str.casefold()
                right = str(value).casefold()
                mask = left == right if op == "equals" else left != right
        result = result.loc[mask.fillna(False)]
    return result


def _result(answer, note, data=None, chart=None):
    return {"answer": answer, "note": note, "data": data, "chart": chart}


def execute_query_plan(df, plan):
    """Validate and execute a structured plan without calling an AI service."""
    if df is None or not isinstance(df, pd.DataFrame) or df.empty:
        raise ValueError("Load a non-empty dataset first.")
    plan = _validate_plan(df, plan)
    op = plan["operation"]
    explanation = str(plan.get("explanation") or "Query completed using the loaded dataset.")

    if op == "clarification":
        return _result(explanation, "Please provide the missing detail.")
    if op == "unsupported":
        return _result(explanation, "This request is not supported by the available dataset or query operations.")

    filtered = _apply_filters(df, plan.get("filters", []))
    selected = [_column_match(c, df.columns) for c in (plan.get("select_columns") or [])]
    limit = max(1, min(int(plan.get("limit", 100)), 5000))

    if op == "count_rows":
        n = len(filtered)
        return _result(f"{explanation} Result: {n:,} record(s).",
                       f"{n:,} of {len(df):,} original rows matched.",
                       pd.DataFrame({"Metric": ["Matching records"], "Value": [n]}))

    if op == "count_unique":
        col = _column_match(plan["unique_column"], filtered.columns)
        n = int(filtered[col].nunique(dropna=True))
        return _result(f"There are {n:,} unique values in '{col}'.",
                       f"Counted distinct non-empty values across {len(filtered):,} matching rows.",
                       pd.DataFrame({"Column": [col], "Unique values": [n]}))

    if op in {"preview", "filter"}:
        output = filtered[selected] if selected else filtered
        return _result(f"{explanation} Found {len(filtered):,} matching record(s).",
                       f"Showing {min(limit, len(output)):,} row(s).",
                       output.head(limit))

    if op == "describe":
        numeric = filtered.select_dtypes(include="number").copy()
        for col in selected or []:
            if col not in numeric and col in filtered:
                converted = pd.to_numeric(filtered[col], errors="coerce")
                if converted.notna().any():
                    numeric[col] = converted
        if numeric.empty:
            raise ValueError("No numerical columns are available for descriptive statistics.")
        if selected:
            numeric = numeric[[c for c in selected if c in numeric.columns]]
        return _result(explanation, "Statistics are calculated from the filtered rows.",
                       numeric.describe().T.reset_index(names="Column"))

    if op == "sort":
        col = _column_match(plan["sort_by"], filtered.columns)
        sorted_df = filtered.sort_values(col, ascending=bool(plan.get("ascending", False)),
                                         na_position="last")
        if selected:
            sorted_df = sorted_df[selected]
        return _result(f"{explanation} Showing {min(limit, len(sorted_df)):,} row(s).",
                       f"Sorted by '{col}'.", sorted_df.head(limit))

    if op == "group_aggregate":
        group_col = _column_match(plan["group_by"], filtered.columns)
        agg = plan.get("aggregation", "count")
        measure = plan.get("measure")
        if agg == "count" and not measure:
            grouped = filtered.groupby(group_col, dropna=False).size().reset_index(name="count")
            value_col = "count"
        else:
            measure = _column_match(measure, filtered.columns)
            values = pd.to_numeric(filtered[measure], errors="coerce")
            if values.notna().sum() == 0:
                raise ValueError(f"'{measure}' does not contain usable numerical values.")
            working = filtered.assign(**{measure: values})
            grouped = working.groupby(group_col, dropna=False)[measure].agg(agg).reset_index()
            value_col = measure
        grouped = grouped.sort_values(value_col, ascending=bool(plan.get("ascending", False)),
                                      na_position="last").head(min(limit, 500))
        chart = px.bar(grouped, x=group_col, y=value_col,
                       title=f"{agg.title()} of {value_col} by {group_col}")
        return _result(explanation,
                       f"Calculated {agg} from {len(filtered):,} matching row(s), grouped by '{group_col}'.",
                       grouped, chart)

    if op == "monthly_growth":
        date_col = _column_match(plan["sort_by"], filtered.columns)
        measure = _column_match(plan["measure"], filtered.columns)
        dates = pd.to_datetime(filtered[date_col], errors="coerce", format="mixed")
        values = pd.to_numeric(filtered[measure], errors="coerce")
        monthly = pd.DataFrame({"Month": dates.dt.to_period("M").astype("string"),
                                measure: values}).dropna(subset=["Month", measure])
        monthly = (monthly.groupby("Month", as_index=False)[measure].sum()
                   .sort_values("Month"))
        if len(monthly) < 2:
            raise ValueError("At least two months of valid data are needed for monthly growth.")
        monthly["Growth_Percent"] = monthly[measure].pct_change() * 100
        growth = monthly.dropna(subset=["Growth_Percent"])
        best = growth.loc[growth["Growth_Percent"].idxmax()]
        chart = px.line(monthly, x="Month", y=measure, markers=True,
                        title=f"Monthly {measure}")
        return _result(
            f"Highest month-over-month growth in {measure} was {best['Month']} ({best['Growth_Percent']:.2f}%).",
            "Growth is calculated from monthly sums compared with the previous month.",
            monthly, chart
        )

    raise ValueError(f"Operation '{op}' is not implemented.")


def answer_question(df, question):
    """Use Gemini to plan a question, then execute it locally with Pandas."""
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Enter a question first.")
    plan = _gemini_plan(df, question.strip())
    return execute_query_plan(df, plan)
