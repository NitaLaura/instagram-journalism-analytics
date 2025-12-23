from extract.instagram_api import extract_instagram_data
from transform.normalize import normalize_data
from load.bigquery_loader import load_to_bigquery


def main():
    print("🚀 Starting ETL pipeline...")

    print("📥 Extracting data from Instagram API...")
    raw_data = extract_instagram_data()

    print("🧹 Transforming and normalizing data...")
    transformed_data = normalize_data(raw_data)

    print("📤 Loading data into BigQuery...")
    load_to_bigquery(transformed_data)

    print("✅ ETL pipeline finished successfully!")


if __name__ == "__main__":
    main()
