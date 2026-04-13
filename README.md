# Game Backlog API

A RESTful backend application built with **Django REST Framework** that allows authenticated users to manage a personal video game backlog.

This project demonstrates backend engineering fundamentals including API design, authentication, database modeling, containerization, and user-scoped data access.

Repository: https://github.com/jao-o/game-backlog

---

## Project Purpose

This project was built as part of backend developer upskilling through project-based learning. It focuses on implementing real-world backend patterns commonly used in production systems:

- JWT authentication
- REST API architecture
- UUID-based data modeling
- Ownership-based query filtering
- Containerized backend setup using Docker
- Clean separation of application concerns

---

## Tech Stack

### Backend

- Python
- Django
- Django REST Framework

### Authentication

- JSON Web Tokens (SimpleJWT)

### Database

- PostgreSQL (production recommended)
- SQLite (development)

### DevOps

- Docker
- Git / GitHub

### Tools

- Postman

### Frontend (Planned)

- React.js

---

## Features

### Authentication

- User registration endpoint
- JWT login
- Token refresh
- Protected routes
- User-isolated data access

### Game Backlog Management

Each authenticated user maintains a personal collection of games.

#### Game Fields

- Title
- Status (UNPLAYED, PLAYING, DROPPED, FINISHED)
- Hours Played
- Date Finished
- Rating (1–5)
- UUID primary key

---

## Business Rules

- Games may only be rated when marked as `FINISHED`
- Rating must be between **1 and 5**
- `date_finished` is required when status is `FINISHED`
- Users can only view and modify their own games

---

## Project Structure

```bash
game-backlog/
│
├── config/        # Django project configuration
├── accounts/      # Authentication endpoints
├── games/         # Game backlog domain logic
├── manage.py
└── requirements.txt
```
