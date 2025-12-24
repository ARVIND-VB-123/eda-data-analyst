import io
import json
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt



def load_data(file):
    name = file.name
    suffix = Path(name).suffix.lower()
    raw = file.getvalue()

    if suffix == ".csv":
        return pd.read_csv(io.BytesIO(raw))

    if suffix in [".xls", ".xlsx"]:
        return pd.read_excel(io.BytesIO(raw))

    if suffix == ".json":
        data = json.loads(raw.decode("utf-8", errors="ignore"))
        if isinstance(data, list):
            return pd.DataFrame(data)
        raise ValueError("JSON must be a list of records")

    raise ValueError("Unsupported file format")



def dataset_summary(df):
    return df.describe(include="all")


def missing_values(df):
    return df.isnull().sum().to_frame("missing_count")


def data_types(df):
    return df.dtypes.to_frame("dtype")



def numeric_summary(df):
    return df.select_dtypes(include="number").describe()


def histogram(df, column):
    ax = df[column].dropna().hist(bins=30)
    ax.set_title(f"Histogram of {column}")
    fig = ax.get_figure()
    return fig


def boxplot(df, column):
    ax = df.boxplot(column=column)
    fig = ax.get_figure()
    return fig



def categorical_top(df, column):
    return df[column].value_counts().head(10).to_frame("count")


def categorical_distribution(df, column):
    ax = df[column].value_counts().head(10).plot(kind="bar")
    ax.set_title(f"Top values of {column}")
    fig = ax.get_figure()
    return fig



def scatter_plot(df, x, y):
    ax = df.plot.scatter(x=x, y=y)
    ax.set_title(f"{y} vs {x}")
    fig = ax.get_figure()
    return fig


def correlation_matrix(df):
    return df.select_dtypes(include="number").corr()
