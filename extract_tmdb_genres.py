import os
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

# If TMDb hasnt answered within 30 seconds , give up instead of hanging forever
REQUEST_TIMEOUT_SECONDS = 30
RAW_FOLDER = Path("data/raw/tmdb_genres")


load_dotenv()
api_key = os.getenv("TMDB_API_KEY")
url = "https://api.themoviedb.org/3/genre/movie/list"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

RAW_FOLDER.mkdir(parents=True, exist_ok=True)

# Genres come in one reply with no pages, so there is no loop and no "page" parameter
params = {
    "api_key": api_key
}

print("Fetching movie genres")
response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT_SECONDS)
print("Status code:", response.status_code)

# Stop here if the request failed , so an error is never saved as data
if response.status_code != 200:
    raise RuntimeError(f"TMDb request failed with status code {response.status_code}: {response.text}")

data = response.json()
genres = data["genres"]
print("Genres received:", len(genres))

# save the reply exactly as it arrived
file_path = RAW_FOLDER / f"movie_genres_{timestamp}.json"
with open(file_path, "w", encoding="utf-8") as file:
    file.write(response.text)
print("Saved raw reply to", file_path)
