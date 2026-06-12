import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["REST_COUNTRIES_API_KEY"]
BASE = "https://api.restcountries.com/countries/v5"
HEADERS = {"Authorization": f"Bearer {API_KEY}"}
OUTPUT_DIR = "responses"


def save(filename, params=None):
    resp = requests.get(BASE, headers=HEADERS, params=params, verify=False)
    data = resp.json()
    with open(os.path.join(OUTPUT_DIR, filename), "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✓ {filename}")


save("01_get_all.json")
save("02_search_united_states.json", {"q": "United States"})
save("03_search_germany.json", {"q": "Germany"})
save("04_region_europe.json", {"region": "Europe"})
save("05_region_asia.json", {"region": "Asia"})
save("06_exact_new_zealand.json", {"q": "New Zealand", "exact": "true"})
save("07_nonexistent_name.json", {"q": "Nonexistentcountryxyz"})
save("08_nonexistent_exact.json", {"q": "Atlantis", "exact": "true"})
