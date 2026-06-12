# REST Countries API Test Automation

Automated API tests for [restcountries.com](https://restcountries.com) v5 using Python, pytest, and requests.

## Test Coverage

| Endpoint | Scenarios |
|----------|-----------|
| GET /countries/v5 | Returns list with required fields (names, codes, capitals, region, population, flag) |
| GET /countries/v5?q={name} | Search returns matching result with correct alpha_2 code; nonexistent name returns empty |
| GET /countries/v5?region={region} | All results belong to specified region (Europe, Asia) |
| GET /countries/v5?q={name}&exact=true | Exact match returns country by name; nonexistent returns empty list |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
REST_COUNTRIES_API_KEY=<your_api_key>
```

## Run Tests

```bash
pytest -v
```

## Run with detailed output

```bash
pytest -v --tb=short
```
