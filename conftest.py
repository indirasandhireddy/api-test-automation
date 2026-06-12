import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.restcountries.com/countries/v5"
API_KEY = os.environ["REST_COUNTRIES_API_KEY"]


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def get(base_url):
    def _get(path="", **kwargs):
        headers = {"Authorization": f"Bearer {API_KEY}"}
        return requests.get(f"{base_url}{path}", headers=headers, verify=False, **kwargs)
    return _get
