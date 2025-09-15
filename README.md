# Django Weather API

This is a Django web application that fetches weather data from the public Open-Meteo API, stores it in a local SQLite database, and exposes it via its own RESTful API.

## Features

*   Fetches current weather data (temperature and wind speed) for a fixed location (Berlin, Germany).
*   Stores the collected data in a local SQLite database.
*   Exposes a RESTful API to query the stored weather data.
*   Includes a comprehensive test suite.

## Project Structure

```
.
├── core/                 # Django project directory
│   ├── settings.py
│   └── urls.py
├── weather/              # Django app directory
│   ├── migrations/
│   ├── management/       # Custom management commands
│   │   └── commands/
│   │       └── fetch_weather.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   └── views.py
├── manage.py             # Django's command-line utility
└── requirements.txt      # Python dependencies
```

## Setup and Installation

Follow these steps to get the project up and running on your local machine.

### 1. Prerequisites

*   Python 3.8+
*   `pip` for package management

### 2. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 3. Set Up a Virtual Environment

It is highly recommended to use a virtual environment to manage project dependencies.

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

### 4. Install Dependencies

Install all the required packages from `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 5. Run Database Migrations

Apply the database migrations to create the necessary tables in the `db.sqlite3` file.

```bash
python manage.py migrate
```

## How to Use

### 1. Fetch Weather Data

Run the custom management command to fetch the latest weather data from the Open-Meteo API.

```bash
python manage.py fetch_weather
```

This command will fetch the current weather for Berlin and store it as a new entry in the database. You can run this command multiple times to populate the database with more data points.

### 2. Start the Development Server

Start the Django development server to run the application locally.

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`.

### 3. Access the API

You can access the RESTful API endpoints using a web browser or a tool like `curl`.

*   **List all stored weather data:**
    ```bash
    curl http://127.0.0.1:8000/api/weather/
    ```

*   **Retrieve a specific data point by its ID:**
    ```bash
    curl http://127.0.0.1:8000/api/weather/1/
    ```

You can also access the browsable API provided by Django REST Framework by navigating to `http://127.0.0.1:8000/api/weather/` in your web browser.

## Running Tests

To run the test suite, use the following command:

```bash
python manage.py test weather
```
