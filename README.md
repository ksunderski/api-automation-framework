## Project Overview

This is a Python API automation framework that uses pytest as the test framework and the requests library for HTTP communication.

It tests JSONPlaceholder resources including `/users`, `/posts`, and `/comments`.

The framework was developed as a portfolio and learning project to demonstrate API test automation against https://jsonplaceholder.typicode.com/.

It demonstrates HTTP testing, reusable request handling, configuration, fixtures, parameterization, request logging, and JUnit XML reporting.

## Tech Stack

* **Python** — programming language
* **pytest** — test framework and test runner
* **requests** — library for sending HTTP requests
* **Git** — version control system

## Project Structure

```text
api-automation-framework/
├── clients/
│   ├── __init__.py
│   └── api_client.py
├── config/
│   ├── __init__.py
│   └── config.py
├── reports/
├── tests/
│   ├── conftest.py
│   ├── test_comments.py
│   ├── test_posts.py
│   └── test_users.py
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
```

* **`clients/`** — contains the reusable API client responsible for URL construction, HTTP requests, and request logging.
* **`config/`** — contains runtime configuration. Currently, it contains `BASE_URL`, including the default value and environment-variable override.
* **`tests/`** — contains test modules for users, posts, and comments, including test scenarios and assertions. It also contains shared pytest fixtures in `conftest.py`.
* **`reports/`** — stores generated execution reports. The directory is ignored by Git.
* **`pytest.ini`** — configures the test discovery path and logging threshold.

## Setup

### 1. Clone the repository

```
git clone <repository-url>
```

### 2. Navigate to the project directory

```
cd api-automation-framework
```

### 3. Create a virtual environment

```
python3 -m venv venv
```

### 4. Activate the virtual environment

```
source venv/bin/activate
```

### 5. Install dependencies

```
pip install -r requirements.txt
```

## Running Tests

Run the full test suite:

```
python -m pytest
```

Run the full test suite with verbose output:

```
python -m pytest -v
```

Run a specific test module:

```
python -m pytest tests/test_users.py
```

Run a specific test:

```
python -m pytest tests/test_users.py::test_get_user_by_id
```

## Configuration

`BASE_URL` is configured in `config/config.py`. If no `BASE_URL` environment variable is provided, the framework uses the default JSONPlaceholder base URL.

The base URL can be overridden at runtime using an environment variable:

```
BASE_URL="https://your-api-url.com" python -m pytest
```

The target API must support the endpoints and response structures expected by the tests.

## Test Coverage

* **Users:** GET, POST, PATCH, DELETE
* **Posts:** GET, POST
* **Comments:** GET

### Negative Testing

Negative GET scenarios cover nonexistent users, posts, and comments. The tests verify that nonexistent resources return a `404` status code and an empty response body `{}`.

### Parameterization

Pytest parameterization is used for:

* Negative GET scenarios across users, posts, and comments.
* POST creation tests using two different post payloads.

Parameterization reduces duplicated test code when the test logic and assertions remain the same while the input data changes. Each parameterized input is executed and reported as a separate test case.

## Request Logging

Request logging captures three pieces of information: the HTTP method, request URL, and response status code.

Logging is centralized in `ApiClient`, so requests made through the client provide consistent logging without duplicating logging logic in individual tests. This information can be used to help debug failed requests.

## Test Reporting

A JUnit XML report can be generated when running the test suite:

```
python -m pytest --junitxml=reports/report.xml
```

To run the suite with more detailed terminal output while also generating the report:

```
python -m pytest -v --junitxml=reports/report.xml
```

The generated report is saved to `reports/report.xml`.

The `reports/` directory is ignored by Git because test reports are generated execution artifacts and can be recreated by running the test suite.

## Architecture / How It Works

Pytest starts the test run and uses the configuration in `pytest.ini` to discover tests in the `tests/` directory.

When a test requires the `api_client` fixture, pytest finds the fixture in `conftest.py` and executes it. The fixture creates an `ApiClient` object, which pytest injects into the test.

The test uses the client to make an API request, for example `api_client.get("/users/1")`. `ApiClient` constructs the full URL using `BASE_URL` and the endpoint, then sends the HTTP request using the `requests` library.

After the API returns an HTTP response, `ApiClient` logs the HTTP method, URL, and status code and returns the complete `Response` object to the test.

The test then validates information such as `response.status_code` and `response.json()` using assertions.
