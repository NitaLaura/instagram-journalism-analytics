import pandas as pd


def normalize_data(raw_data):
    """
    Transforms raw Instagram data into a structured DataFrame.
    """

    print("📊 Normalizing data...")

    df = pd.DataFrame(raw_data)

    df["date"] = pd.to_datetime(df["date"])

    return df
