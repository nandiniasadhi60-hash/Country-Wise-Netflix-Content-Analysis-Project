
import polars as pl

data = {
    "Country": ["India", "USA", "Japan"],
    "Movies": [100, 200, 150]
}

df = pl.DataFrame(data)

print("Polars installed successfully!")
print(df)
