HEADERS: dict[str, str] = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}
RAW_DIR = "data/raw"
JSON_DIR = "data/cleaned"
LOG_DIR = "data/logs"

URLS: list[str] = ["https://weworkremotely.com/remote-jobs/search?term=developer",
                   "https://remoteok.com/remote-dev-jobs", "https://remotive.com/api/remote-jobs?category=software-dev"]
