#titanic_functions.py
"""
Functions for Titanic Data Analysis
Developer: Jose Mon
"""

import pandas as pd

def load_data(filename):
    return pd.read_csv(filename)

def show_pandas_version():
    print(pd.__version__)

def display_data(df):
    print(df.head())
    print(df.info())

def print_total_passengers(df):
    print("Total number of passengers:", len(df))

def print_total_perished(df):
    total = len(df[df["survived"] == "no"])
    print("Total number perished:", total)

def print_total_males_perished(df):
    males_perished = len(df[(df["survived"] == "no") & (df["gender"] == "male")])
    print("Total males perished:", males_perished)

def print_percentage_males_perished(df):
    total_perished = len(df[df["survived"] == "no"])
    males_perished = len(df[(df["survived"] == "no") & (df["gender"] == "male")])
    percentage = (males_perished / total_perished) * 100
    print(f"Percentage of males who died from total perished: {percentage:.2f}%")

def print_age_extremes_count(df):
    count = len(df[(df["age"] > 70) | (df["age"] < 5)])
    print("Total number of passengers older than 70 OR younger than 5:", count)

def print_unique_countries(df):
    unique = df["country"].nunique()
    print("Total number of unique home countries:", unique)

def print_unique_excluding(df, exclude_list):
    filtered = df[~df["country"].isin(exclude_list)]
    print("Total number of unique home countries (excluding specific):", filtered["country"].nunique())
