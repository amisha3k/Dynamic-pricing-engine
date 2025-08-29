import pandas as pd

def load_flight_data(path: str):
    """
    Load Kaggle flight dataset.
    Args:
        path (str): Path to the CSV file (e.g. data/raw/flight_fare.csv)
    Returns:
        pd.DataFrame
    """
    df = pd.read_csv(path)
    return df

if __name__ == "__main__":
    # Test run
    try:
        df = load_flight_data("data/raw/flight_fare.csv")
        print("✅ Flight data loaded successfully!")
        print(df.head())
    except FileNotFoundError:
        print("⚠️ Please download the Kaggle flight dataset and save it as data/raw/flight_fare.csv")
