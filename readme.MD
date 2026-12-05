# JobMatch API

A simple REST API built with **FastAPI** and **Pydantic v2**.

This project provides a minimal example of how to build an API using FastAPI, validate request data with Pydantic, and return structured JSON responses.

The goal is to demonstrate the core features of these frameworks without introducing unnecessary complexity or additional dependencies.

## Features

- REST API endpoints with FastAPI.
- Request and response validation using Pydantic.
- Automatic OpenAPI documentation with Swagger UI.
- Simple job skills matching functionality.

## Tech Stack

- **Python 3.11+**
- **FastAPI**
- **Pydantic v2**
- **Uvicorn**
- **pytest** (testing)

## Getting Started

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -e . --group dev
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation:

**http://127.0.0.1:8000/docs**

## Example Request

`POST /analyze`

```json
{
  "job_title": "AI Engineer",
  "required_skills": ["Python", "FastAPI", "Docker", "Azure"]
}
```

The API returns a structured response containing the job title, matching score, matched skills, and missing skills.

*Note: The initial version uses placeholder matching results. The matching logic is intended as a small extension to the example.*

## Project Scope

JobMatch API is intentionally small and focused. It demonstrates fundamental FastAPI and Pydantic concepts rather than providing a production-ready job matching system.

No database, authentication, external APIs, or AI services are required.