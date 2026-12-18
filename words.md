# Extraction from an API (TMDb)

## What extract_tmdb.py does
- It gets data from the TMDb API, page by page, and saves each page in data/raw/tmdb.
- data/raw is our evidence and our history. The API changes over time, so we can't go back and ask what it said before.

## Why we save response.text and not data
- response.text is the reply exactly as it came, untouched.
- data = response.json() is a translated copy (a Python dictionary), used only to check and use the reply. It lives in memory and disappears when the script ends.

## Why we check the status code
- Errors also come back as text (often JSON), so they look like data.
- If the status code is not 200, we stop. Otherwise we would save errors into data/raw/tmdb.
- Not every reply is JSON. A broken server can send an HTML page, so we check the status first.

## Why each file has a timestamp
- So a new run never overwrites an old file. Writing with "w" replaces a file with the same name, silently.

## Words
- **Pagination**: APIs don't give you everything at once because the data is too big. It comes in pages, and flipping through the pages in a loop to get all of it is pagination.
- **Timeout**: how long we wait for the server before giving up (30 seconds), so the script never hangs forever.
- **API**: a door into someone else's data. You can't touch their database, so you send a request and they send back a reply.
- **Endpoint**: the part of the URL that says *which* data you want, e.g. /movie/popular.
- **Parameter**: an option you send with the request, after the ? in the URL, e.g. page=2. In Python it goes in the params dictionary.
- **GET**: the kind of request that only *reads* data and never changes anything.
- **Status code**: a number on every reply saying how it went. 200 = OK, 401 = not allowed (bad key), 404 = endpoint doesn't exist, 429 = too many requests, 500+ = the server has a problem.
- **JSON**: a text format for data, with { } for objects, [ ] for lists, and "key": value pairs. It can hold lists inside things, which a CSV can't.


# Checking data with pandas

## What automatic checks catch and miss
- pandas answers exactly the question I ask, nothing more.
- isna() only counts truly EMPTY cells. "unknown" is text, so it is not counted. That is missing data in disguise.
- pandas doesn't know what the data means. It doesn't know tickets can't be negative, or that every sale should point to a real movie.
- In ticket_sales.csv the general profile only caught the blank city. It missed the -5 tickets, the different date format and the unknown movie_id.

## So why use pandas?
- I find a rule once, then pandas checks it on every row, every run. My eyes can check 6 rows, not 6 million.
- The real-world rules are MY job. pandas does the counting.

## The way around it
- Write my own checks, e.g. table[table["tickets_sold"] < 0] finds negative tickets.
- Tell read_csv which words mean missing: na_values=["unknown"]. Only after I've decided that's what they mean.
- In DE06, dbt tests are the same idea: rules like "not empty", "only these values", "must exist in the other table".

## Looks wrong but isn't
- The same sale_date appears more than once. That's fine: many sales can happen on one day.