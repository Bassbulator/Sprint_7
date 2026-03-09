# Scooter API Tests

API tests for the Scooter orders service (https://qa-scooter.praktikum-services.ru/).  
Uses **Page Object Model** for API: base client, courier client, order client.

## Setup

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest tests/ -v --alluredir=allure-results
```

## Allure report

1. Run tests (they write results to `allure-results/`).
2. Generate and open report:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Or serve from results without saving report:

```bash
allure serve allure-results
```

(Requires [Allure Commandline](https://docs.qameta.io/allure/#_installing_a_commandline).)

## Structure

- **config.py** — base URL
- **api/** — POM API clients: `BaseAPI`, `CourierAPI`, `OrderAPI`
- **helpers/** — `register_new_courier_and_return_login_password()` for test data
- **tests/** — test classes per endpoint:
  - `test_create_courier.py` — POST /api/v1/courier
  - `test_courier_login.py` — POST /api/v1/courier/login
  - `test_create_order.py` — POST /api/v1/orders (parameterized by color)
  - `test_orders_list.py` — GET /api/v1/orders

Test data is created before tests and removed after (courier cleanup via login + delete).
