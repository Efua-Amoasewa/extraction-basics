import pandas as pd

# A tiny made-up table: 2 movies, each with a LIST of genres
movies = pd.DataFrame([
    {"id": 238, "title": "The Godfather", "genre_ids": [18, 80]},
    {"id": 500, "title": "Toy Movie",     "genre_ids": [16, 35, 10751]},
])

exploded = movies.explode("genre_ids")
print(movies)
print(exploded)
print("Rows before:", len(movies), " Rows after:", len(exploded))
