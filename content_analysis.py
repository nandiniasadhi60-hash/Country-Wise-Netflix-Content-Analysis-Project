
import polars as pl
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Input and output files
INPUT_FILE = BASE_DIR / "netflix_cleaned.csv"
OUTPUT_FILE = BASE_DIR / "content_type_chart.png"

# Step 1: Load cleaned dataset
try:
    df = pl.read_csv(INPUT_FILE)

    print("\nNetflix Content Type Analysis")
    print("=" * 40)

    # Step 2: Calculate Movies and TV Shows
    content_counts = (
        df.group_by("type")
        .agg(pl.len().alias("count"))
        .sort("count", descending=True)
    )

    print("\nContent Distribution:")
    print(content_counts)

    # Step 3: Get chart data
    labels = content_counts["type"].to_list()
    values = content_counts["count"].to_list()

    # Step 4: Calculate percentages
    total = sum(values)

    print("\nContent Percentages:")
    for label, value in zip(labels, values):
        percentage = (value / total) * 100
        print(f"{label}: {percentage:.2f}%")

    # Step 5: Create visualization
    plt.figure(figsize=(9, 6))

    bars = plt.bar(
        labels,
        values,
        color=["skyblue", "orange"]
    )

    plt.title("Netflix Movies vs TV Shows Analysis")
    plt.xlabel("Content Type")
    plt.ylabel("Number of Titles")
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    # Display values on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            str(int(height)),
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    # Step 6: Save chart
    plt.savefig(OUTPUT_FILE)

    print("\nChart saved successfully!")
    print(f"Output file: {OUTPUT_FILE}")

    plt.show()

except FileNotFoundError:
    print("Error: netflix_cleaned.csv not found!")

except Exception as e:
    print("An error occurred:", e)
