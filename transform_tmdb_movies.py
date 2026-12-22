import json
from pathlib import Path

import pandas as pd

RAW_FOLDER = Path("data/raw/tmdb")
GENRES_RAW_FOLDER = Path("data/raw/tmdb_genres")
PROCESSED_FOLDER = Path("data/processed")

# The fields we need. Everything else in the raw reply is dropped.
MOVIE_COLUMNS = [
    "id", "title", "original_title", "original_language", "overview",
    "adult", "genre_ids", "popularity", "release_date",
    "vote_average", "vote_count", "extracted_at",
]


# ---------- 1. Read every movie JSON file into one big table ----------
json_files = sorted(RAW_FOLDER.glob("popular_*.json"))
print("JSON files found:", len(json_files))

page_tables = []

for json_path in json_files:
    with open(json_path, encoding="utf-8") as file:
        data = json.load(file)

    page_table = pd.DataFrame(data["results"])

    # File name looks like popular_page1_20261221_153420 -> date is part 2, time is part 3
    parts = json_path.stem.split("_")
    extracted_at = parts[2] + "_" + parts[3]
    page_table["extracted_at"] = extracted_at

    page_tables.append(page_table)

all_rows = pd.concat(page_tables, ignore_index=True)
print("Rows from all files:", len(all_rows))


# ---------- 2. Keep one row per movie: the newest copy ----------
# Oldest first, newest last, so keep="last" keeps each movie's newest copy
all_rows = all_rows.sort_values("extracted_at")
newest_rows = all_rows.drop_duplicates(subset="id", keep="last")

movies = newest_rows[MOVIE_COLUMNS]
print("Movies table shape:", movies.shape)


# ---------- 3. Link table: one row per (movie, genre) ----------
movie_genres = movies[["id", "genre_ids"]].explode("genre_ids", ignore_index=True)
movie_genres = movie_genres.rename(columns={"id": "movie_id", "genre_ids": "genre_id"})

# A movie with no genres gives an empty link row after explode: it links to nothing, so drop it.
# The movie itself stays in movies.csv.
movie_genres = movie_genres.dropna(subset=["genre_id"])
movie_genres["genre_id"] = movie_genres["genre_id"].astype("int64")
print("Movie genres table shape:", movie_genres.shape)


# ---------- 4. Genres table from the newest genres file ----------
# Genres rarely change, so we only need the newest file. [-1] means "last in the list".
genre_files = sorted(GENRES_RAW_FOLDER.glob("movie_genres_*.json"))
newest_genre_file = genre_files[-1]

with open(newest_genre_file, encoding="utf-8") as file:
    genres_data = json.load(file)

genres = pd.DataFrame(genres_data["genres"])
print("Genres table shape:", genres.shape)


# ---------- 5. Save the three clean tables ----------
# Processed files are rebuilt from raw on every run, so overwriting them is fine
PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)
movies.to_csv(PROCESSED_FOLDER / "movies.csv", index=False)
movie_genres.to_csv(PROCESSED_FOLDER / "movie_genres.csv", index=False)
genres.to_csv(PROCESSED_FOLDER / "genres.csv", index=False)
print("Saved 3 CSV files to", PROCESSED_FOLDER)