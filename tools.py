import os
import re
import requests
import pandas as pd

DOWNLOAD_DIR = "downloads"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def extract_urls(text: str):
    pattern = r'https?://[^\s]+'
    return re.findall(pattern, text)


def download_file(url: str):

    filename = os.path.join(
        DOWNLOAD_DIR,
        url.split("/")[-1].split("?")[0]
    )

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    with open(filename, "wb") as f:
        f.write(response.content)

    return filename


def load_dataset(path: str):

    if path.endswith(".csv"):
        return pd.read_csv(path)

    if path.endswith(".xlsx"):
        return pd.read_excel(path)

    if path.endswith(".xls"):
        return pd.read_excel(path)

    if path.endswith(".json"):
        return pd.read_json(path)

    raise Exception("Unsupported file format")



def column_max(df, column):
    return df[column].max()


def column_min(df, column):
    return df[column].min()


def column_mean(df, column):
    return df[column].mean()


def column_sum(df, column):
    return df[column].sum()


def column_count(df):
    return len(df)


def analyze_dataset(question):

    urls = extract_urls(question)

    if len(urls) == 0:
        return None

    file = download_file(urls[0])

    df = load_dataset(file)

    summary = {
        "columns": list(df.columns),
        "rows": int(len(df)),
        "dtypes": {column: str(dtype) for column, dtype in df.dtypes.items()},
        "preview": df.head(5).to_dict(orient="records"),
    }

    question_lower = question.lower()

    if "average" in question_lower:

        for col in df.columns:

            if col.lower() in question_lower:

                return {
                    "column": col,
                    "value": column_mean(df, col)
                }

    if "maximum" in question_lower or "highest" in question_lower:

        for col in df.columns:

            if col.lower() in question_lower:

                return {
                    "column": col,
                    "value": column_max(df, col)
                }

    if "minimum" in question_lower:

        for col in df.columns:

            if col.lower() in question_lower:

                return {
                    "column": col,
                    "value": column_min(df, col)
                }

    if "count" in question_lower:

        return {
            "rows": column_count(df)
        }

    return summary

def download(url):

    filename = url.split("/")[-1].split("?")[0]

    path = os.path.join(DOWNLOAD_DIR, filename)

    r = requests.get(url, timeout=60)

    r.raise_for_status()

    with open(path, "wb") as f:
        f.write(r.content)

    return path


def load(path):

    if path.endswith(".csv"):
        return pd.read_csv(path)

    if path.endswith(".xlsx"):
        return pd.read_excel(path)

    if path.endswith(".json"):
        return pd.read_json(path)

    raise Exception("Unsupported file")