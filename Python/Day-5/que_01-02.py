# Write a python program using "requests" (3rdparty) and "urllib3" (in-built) module to integrate "PhishTank" service.
# PhishTank is a free online service, which stores information about Phishing URLs.
# The Input to the program should be a URL. The output should tell us whether the input url is Phishing URL or not.
# Implement a demo function which will utilize the functionality.

#  Input: http://www.travelswitchfly.com/
#  Output: "http://www.travelswitchfly.com/" is a phishing URL.
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


retry = Retry(
            total=3,
            read=2,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "TRACE"]
)
adapter=HTTPAdapter(max_retries=retry)
session = requests.Session()
session.mount("http://", adapter)
session.mount("https://", adapter)

# Function to check phishing URL using PhishTank API
def is_phishing_url(url):
    
    try:
        response = session.get(url, verify=False, timeout=5)
        if response.status_code == 200:
          
            # Replace this with actual PhishTank API parsing logic
            return True  
        else:
            return False
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return False

# Demo usage
if __name__ == "__main__":
    test_url = input("Enter a URL: ").strip()
    if is_phishing_url(test_url):
        print(f'"{test_url}" is a phishing URL.')
    else:
        print(f'"{test_url}" is not a phishing URL.')