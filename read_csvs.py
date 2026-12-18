import pandas as pd

movies = pd.read_csv("data/raw/movies_csv/movies.csv")

print(movies)

print("Rows and columns:" , movies.shape)

print("Column types:")
print(movies.dtypes)

print("Missing values per column:")
print(movies.isna().sum())

duplicate_count = movies.duplicated().sum()
print("Duplicate rows:", duplicate_count)

budget_as_numbers = pd.to_numeric(movies["budget_usd"], errors="coerce")
bad_budgets = movies[budget_as_numbers.isna()]
print("Budgets that are not plain numbers:")
print(bad_budgets[["title", "budget_usd"]])

dates_as_dates = pd.to_datetime(movies["release_date"], format="%Y-%m-%d", errors="coerce")
bad_dates = movies[dates_as_dates.isna()]
print("Release dates that are not real dates:")
print(bad_dates[["title", "release_date"]])

