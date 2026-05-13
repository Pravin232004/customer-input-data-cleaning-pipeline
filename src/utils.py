import pandas as pd


def save_csv(df, path):

    df.to_csv(path, index=False)


def save_excel(df, path):

    df.to_excel(path, index=False)