# REST API Testing & Automation Framework

A Python-based REST API testing and automation framework built using **Pytest and Requests** to validate RESTful APIs through positive testing, negative testing, response validation, authentication, and CRUD operations.

**Application Under Test:** [Restful Booker API](https://restful-booker.herokuapp.com)

---

## Project Overview

This project demonstrates an end-to-end API testing framework designed to validate API functionality, response structure, data integrity, authentication, and error handling.

The framework includes reusable API utilities, Pytest fixtures, parameterized test cases, JSON schema validation, and automated test reporting.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pytest | Test automation framework |
| Requests | HTTP API requests |
| JSON Schema | Response structure validation |
| pytest-html | HTML test reports |
| GitHub Actions | CI/CD automation |
| Git & GitHub | Version control |

## Project Structure

```text
rest-api-testing-framework/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── config/
│   └── settings.py
│
├── utils/
│   ├── api_client.py
│   └── test_data.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_bookings.py
│   └── test_health.py
│
├── bug-reports/
│   └── API-BUG-REPORTS.md
│
├── reports/
│   └── .gitkeep
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## API Testing Coverage

### 1. Authentication Testing

- Valid username and password authentication.
- Invalid password validation.
- Invalid username validation.
- Invalid username and password combination.
- Parameterized authentication testing using Pytest.

### 2. Booking API Testing

- Retrieve all booking IDs.
- Retrieve an existing booking.
- Create a new booking.
- Update booking using PUT.
- Partially update booking using PATCH.
- Delete an existing booking.
- Verify non-existent booking returns 404.

### 3. API Response Validation

- HTTP status code validation.
- JSON response validation.
- JSON schema validation.
- Required field validation.
- Data type validation.
- Response value validation.
- Nested JSON object validation.
- Check-in and checkout date logic validation.
- API response time validation.

### 4. Negative API Testing

- Authentication with invalid credentials.
- Creating a booking without firstname.
- Creating a booking with an invalid totalprice.
- Creating a booking with an invalid depositpaid value.
- Creating a booking with an invalid check-in date.
- Retrieving a non-existent booking.

## Documented API Findings

During negative API testing, the following unexpected behaviors were observed:

| Finding | Observed behavior |
|---|---|
| Missing firstname | HTTP 500 Internal Server Error |
| Invalid totalprice | Accepted; returned as null |
| Invalid depositpaid | String "yes" converted to true |
| Invalid check-in date | Returned as malformed date |

Detailed reproduction steps and expected versus actual results are documented in:

`bug-reports/API-BUG-REPORTS.md`

*These are exploratory findings that should be verified against the API contract before being treated as confirmed defects.*

## Installation & Setup

### Prerequisites

- Python 3.10 or above
- Git
- VS Code or another Python IDE

### Step 1: Clone the repository

```bash
git clone https://github.com/divyajaiswal01/rest-api-testing-framework
```

### Step 2: Navigate to the project directory

```bash
cd rest-api-testing-framework
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## Running Tests

### Run the complete test suite

```bash
python -m pytest -v
```

### Run authentication tests

```bash
python -m pytest tests/test_auth.py -v
```

### Run booking tests

```bash
python -m pytest tests/test_bookings.py -v
```

### Run health check tests

```bash
python -m pytest tests/test_health.py -v
```

### Run negative tests

```bash
python -m pytest tests/test_bookings.py -k "without_firstname or invalid_totalprice or invalid_depositpaid or invalid_checkin_date" -v -s
```

## Test Reports

Generate an HTML test report using pytest-html:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

Open the generated report:

```text
reports/report.html
```

The HTML report provides a detailed view of test execution, including passed tests, failed tests, and execution results.

## CI/CD Integration

GitHub Actions is configured to execute the automated test suite whenever changes are pushed or a pull request is created.

This helps identify API test failures automatically and ensures that the framework can be executed consistently in a CI environment.

Workflow configuration:

`.github/workflows/tests.yml`

## Key Learning Outcomes

Through this project, I gained practical experience in:

- REST API testing using Python Requests.
- HTTP methods: GET, POST, PUT, PATCH and DELETE.
- Authentication and token-based authorization.
- Writing reusable API automation utilities.
- Pytest fixtures and parameterization.
- Positive and negative API testing.
- JSON schema and response validation.
- API error handling and defect investigation.
- HTML test reporting.
- GitHub Actions CI/CD integration.

## Author

**Divya Jaiswal**

- GitHub: [divyajaiswal01](https://github.com/divyajaiswal01)
- LinkedIn: [Divya Jaiswal](https://www.linkedin.com/in/divya-jaiswal-82495a2a1/)

---

*This project was developed as a hands-on portfolio project to demonstrate practical API testing and automation skills.*