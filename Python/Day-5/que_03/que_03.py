# Create a simple API Web Server (using FastAPI) similar to PhishTank API service.
# PhishTank is a free online service, which stores information about Phishing URLs.
# It should have one POST endpoint named "checkurl" which accepts the following Request Body Parameters
# and returns the response with following Response Fields.
#          	Implement a demo function which will utilize the functionality
# Request Body Parameter:
# - url: encoded url
# - format: “json” | “xml”
# Response Fields:
# - url: URL passed in input
# - is_valid: yes | no | unknown
# Server will have one static hard-coded csv file with two columns "url" and "is_valid".
# For each request, check if csv file contains entry for that url,
# if yes then return is_valid field accordingly else return is_valid as unknown.
# Sample CSV File:
# url, is_valid
# https://google.com, yes
# https://dummy.com, no


from fastapi import FastAPI
from pydantic import BaseModel
import csv
import os


app = FastAPI()


class CheckUrlRequest(BaseModel):
    url: str
    format: str = "json"


CSV_FILE = os.path.join(os.path.dirname(__file__), "data.csv")


def normalize_url(url: str) -> str:
    """
    Normalize URLs for consistent comparison:
    - Strip spaces
    - Lowercase
    - Remove trailing slash
    - Ensure scheme (http/https) is kept
    """
    url = url.strip().lower()
    if url.endswith("/"):
        url = url[:-1]
    return url


def load_csv():
    """
    Load CSV data into a dictionary with normalized URLs as keys.
    """
    data = {}
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            norm_url = normalize_url(row["url"])
            data[norm_url] = row["is_valid"].strip().lower()
    return data


@app.post("/checkurl")
def check_url(payload: CheckUrlRequest):
    # Reload CSV every request (ensures updated CSV is used)
    url_data = load_csv()

    # Normalize the input URL
    input_url = normalize_url(payload.url)

    is_valid = url_data.get(input_url, "unknown")

    return {
        "url": payload.url,
        "is_valid": is_valid
    }
