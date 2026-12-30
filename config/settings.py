"""Central configuration for the API test framework."""
import os

BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://restful-booker.herokuapp.com"
).rstrip("/")

DEFAULT_TIMEOUT = float(os.getenv("API_TIMEOUT", "15"))
JSON_HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
}
