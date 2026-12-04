
import polars as pl
from pathlib import Path

# Step 1: Set project folder
BASE_DIR = Path(__file__).resolve().parent

# Step 2: Define input and output files
INPUT_FILE = BASE_DIR / "netflix_titles.csv"
OUTPUT_FILE = BASE_DIR / "netflix_cleaned.csv"

def clean_netflix_data():

    print("\nNETFLIX DATA CLEANING PROJECT")
    print("=" * 40)

    try:
        # Step 3: Load original dataset
        df = pl.read_csv(
            INPUT_FILE,
            infer_schema_length=10000,
            null_values=["", "NULL", "null"]
        )

        print("\nOriginal Dataset Loaded Successfully!")
        print("Original Shape:", df.shape)

        # Step 4: Remove duplicate records
        df = df.unique(subset=["show_id"], keep="first")

        # Step 5: Handle missing values
        df = df.with_columns(
            pl.col("director").fill_null("Not Available"),
            pl.col("cast").fill_null("Not Available"),
            pl.col("country").fill_null("Not Available"),
            pl.col("rating").fill_null("Not Rated"),
            pl.col("date_added").fill_null("Not Available"),
            pl.col("duration").fill_null("Not Available"),
            pl.col("listed_in").fill_null("Not Available"),
            pl.col("description").fill_null("No Description")
        )

        # Step 6: Remove extra spaces from text columns
        text_columns = [
            "type", "title", "director", "cast",
            "country", "rating", "duration",
            "listed_in", "description"
        ]

        df = df.with_columns([
            pl.col(column).str.strip_chars()
            for column in text_columns
        ])

        # Step 7: Save cleaned dataset
        df.write_csv(OUTPUT_FILE)

        print("\nData Cleaning Completed Successfully!")
        print("Cleaned Dataset Shape:", df.shape)
        print("Output File:", OUTPUT_FILE)

        print("\nCleaned Dataset Preview:")
        print(df.head(5))

    except FileNotFoundError:
        print("\nError: netflix_titles.csv not found!")
        print("Place the original CSV file inside the project folder.")

    except Exception as e:
        print("\nAn error occurred:", e)


# Step 8: Run the function
if __name__ == "__main__":
    clean_netflix_data()
