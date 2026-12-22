import time

RUN_SECONDS = 30     # how long the loop is allowed to run
PAUSE_SECONDS = 1   # wait between calls so we don't overload the API.
MAX_PAGES = 10    # maximum number of pages to fetch

start = time.time()
page = 1




while True:
    print(f"Fetching page {page}")
    page += 1
    time.sleep(PAUSE_SECONDS)

    elapsed = time.time() - start
    if elapsed > RUN_SECONDS :
        print("Time's up!")
        break
    elif page > MAX_PAGES:
        print("Reached max pages")
        break
        