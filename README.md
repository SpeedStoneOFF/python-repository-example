# Python Repository Example

A simple Python project created as part of the Octagon competency task.

## Requirements

- Python 3.10 or newer
- PostgreSQL

## Running the project

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure database connection in the `.env` file.

Initialize the database:

```bash
python -m app.init_db
```

Run the application:

```bash
uvicorn app.main:app --reload
```

## Running without the API server

To run the application as a regular Python script:

```bash
python -m app.main
```

## API Documentation

After starting the server, the following endpoints are available:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Features

- PostgreSQL database integration
- SQLAlchemy ORM
- CRUD operations for books and categories
- Filtering books by category
- REST API built with FastAPI
- Interactive API documentation with Swagger UI
