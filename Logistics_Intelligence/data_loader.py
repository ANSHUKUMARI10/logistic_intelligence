import pandas as pd
from pathlib import Path


def load_dataset(file_path):
    """Load a CSV or Excel file and return a pandas DataFrame."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    extension = path.suffix.lower()

    try:
        if extension == ".csv":
            try:
                df = pd.read_csv(path, encoding="utf-8")
            except UnicodeDecodeError:
                df = pd.read_csv(path, encoding="latin-1")

        elif extension in [".xlsx", ".xls"]:
            df = pd.read_excel(path)

        else:
            raise ValueError(
                "Unsupported format. Use a CSV, XLSX or XLS file."
            )

    except pd.errors.EmptyDataError:
        raise ValueError("The selected file is empty.")

    except pd.errors.ParserError as error:
        raise ValueError(f"Could not read the CSV file: {error}")

    if df.empty:
        raise ValueError("The dataset contains no rows.")

    if len(df.columns) == 0:
        raise ValueError("The dataset contains no columns.")

    # Remove accidental spaces around column names.
    df.columns = [str(column).strip() for column in df.columns]

    if any(column == "" for column in df.columns):
        raise ValueError("The dataset contains blank column names.")

    if df.columns.duplicated().any():
        duplicates = df.columns[df.columns.duplicated()].tolist()
        raise ValueError(f"Duplicate column names found: {duplicates}")

    return df


if __name__ == "__main__":
    # Change this path to the CSV or Excel file you want to test.
    file_path = "logistics_sample_100.csv"
    try:
        dataset = load_dataset(file_path)

        print("\nDATASET LOADED SUCCESSFULLY")
        print("Rows:", dataset.shape[0])
        print("Columns:", dataset.shape[1])
        print("\nPreview:")
        print(dataset.head())

    except Exception as error:
        print("\nDATA LOADING FAILED")
        print(error)
