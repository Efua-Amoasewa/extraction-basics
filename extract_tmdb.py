import os
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

# If TMDb hasnt answered within 30 seconds , give up instead of hanging forever
REQUEST_TIMEOUT_SECONDS = 30
RAW_FOLDER = Path("data/raw/tmdb")
FIRST_PAGE = 1
LAST_PAGE = 3


load_dotenv()
api_key = os.getenv("TMDB_API_KEY")
url = "https://api.themoviedb.org/3/movie/popular"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

RAW_FOLDER.mkdir(parents=True, exist_ok=True)

for page in range(FIRST_PAGE , LAST_PAGE + 1):
    params = {
    "api_key": api_key,
    "page": page
}
    response = requests.get(url , params=params, timeout=REQUEST_TIMEOUT_SECONDS)
    print("Status code:" , response.status_code)

    # Stop here if the request failed , so an error is never saved as data 
    if response.status_code != 200:
        raise RuntimeError(f"TMDb request failed with status code {response.status_code}: {response.text}")

    data = response.json()
    movies = data["results"]
    print("Movies on this page:" , len(movies))

    
    # save the reply exactly as it arrived
    file_path = RAW_FOLDER / f"popular_page{page}_{timestamp}.json"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(response.text)

    print("Saved raw reply to", file_path)


print("Finished all pages")



    


















