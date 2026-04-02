# Job Tracker API

A real-time REST API for tracking job applications, built with FastAPI, SQLAlchemy, and WebSockets.

## Features

- Full CRUD API for managing job applications
- Real-time WebSocket notifications when applications are added, updated, or deleted
- Auto-generated interactive API documentation at `/docs`
- Containerized with Docker

## Tech Stack

- **FastAPI** — async Python web framework
- **SQLAlchemy** — ORM for database management
- **SQLite** — lightweight file-based database
- **WebSockets** — real-time bidirectional communication
- **Docker** — containerization

## Run Locally

### With Docker

docker build -t job-tracker-api .
docker run -p 8000:8000 job-tracker-api

### Without Docker

pip install -r requirements.txt
uvicorn app.main:app --reload

Visit `http://127.0.0.1:8000/docs` to explore the API.

## API Endpoints

| Method | Endpoint           | Description                     |
| ------ | ------------------ | ------------------------------- |
| GET    | /applications      | Get all job applications        |
| GET    | /applications/{id} | Get a single application        |
| POST   | /applications      | Add a new application           |
| PUT    | /applications/{id} | Update an application           |
| DELETE | /applications/{id} | Delete an application           |
| GET    | /stats             | Get application statistics      |
| WS     | /ws                | WebSocket for real-time updates |
