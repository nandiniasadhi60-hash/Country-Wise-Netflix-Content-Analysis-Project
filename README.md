
# Netflix Country-Wise Content Analysis

## Project Description
This project analyzes Netflix content availability across different countries using Python and Polars. It identifies countries with the highest number of movies and TV shows and visualizes country-wise content distribution using bar charts.

## Objectives
- Analyze Netflix content across different countries.
- Identify countries with the highest content availability.
- Calculate country-wise movie counts.
- Calculate country-wise TV show counts.
- Visualize the top 10 countries.
- Generate a country-wise analysis report.

## Technologies Used
- Python
- Polars
- Matplotlib
- VS Code

## Project Structure

NetflixCountryAnalysis/
│
├── data/
│   └── netflix_titles.csv
│
├── output/
│   ├── country_analysis.csv
│   └── country_chart.png
│
├── country_analysis.py
├── requirements.txt
├── README.md
└── .gitignore

## Dataset
Dataset Name: Netflix Movies and TV Shows

Dataset Link:
https://www.kaggle.com/datasets/shivamb/netflix-shows

The dataset contains:
- Show ID
- Type
- Title
- Director
- Cast
- Country
- Release Year
- Rating
- Duration
- Listed In

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Requirements

```text
polars
matplotlib
```

## Data Analysis Process

1. Load the Netflix dataset using Polars.
2. Handle missing country values.
3. Split multiple country names.
4. Group the data by country.
5. Calculate total titles, movies, and TV shows.
6. Identify the top 10 countries.
7. Create a bar chart using Matplotlib.
8. Save the analysis results as CSV.

## How to Run

Step 1: Open the project in VS Code.

Step 2: Open the terminal.

Step 3: Install dependencies:

```bash
pip install -r requirements.txt
```

Step 4: Run the Python program:

```bash
python country_analysis.py
```

## Output Files

The project automatically generates:

1. country_analysis.csv
   - Contains country-wise Netflix content counts.
   - Includes total titles, movies, and TV shows.

2. country_chart.png
   - Displays the top 10 countries with the highest Netflix content.

## Conclusion

This project provides insights into the global distribution of Netflix movies and TV shows. It uses Polars for efficient data analysis and Matplotlib for visualization.

## Author
Asadhi Nandini
