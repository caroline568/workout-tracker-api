# Workout Tracker API

A RESTful backend API for managing workout routines and exercises, built with **Flask**, **SQLAlchemy**, and **Marshmallow**.

The application allows personal trainers or fitness applications to create workouts, manage reusable exercises, and associate exercises with individual workouts while tracking sets, repetitions, or exercise duration.

This project demonstrates REST API design, relational database modeling, validation, and data serialization using modern Flask development practices.

---

## Features

* RESTful API architecture
* Workout management
* Exercise management
* Many-to-many database relationships
* Data validation
* SQLAlchemy ORM
* Marshmallow serialization
* Database migrations
* Seed data for testing

---

## Tech Stack

* Python
* Flask
* SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite

---

## Data Model

The application consists of three related models:

* **Workout** – stores workout sessions.
* **Exercise** – stores reusable exercise definitions.
* **WorkoutExercise** – joins workouts and exercises while storing workout-specific information such as sets, reps, or duration.

This relationship allows an exercise to appear in multiple workouts while maintaining independent workout statistics.

---

## API Endpoints

### Workouts

* `GET /workouts`
* `GET /workouts/<id>`
* `POST /workouts`
* `DELETE /workouts/<id>`
* `POST /workouts/<id>/exercises`

### Exercises

* `GET /exercises`
* `GET /exercises/<id>`
* `POST /exercises`
* `DELETE /exercises/<id>`

---

## Running the Project

```bash
pipenv install
pipenv shell

flask db upgrade
python seed.py

flask run
```

---

## Learning Outcomes

This project strengthened my understanding of:

* REST API development
* SQLAlchemy ORM
* Many-to-many database relationships
* Data validation
* Marshmallow serialization
* Database migrations
* Backend architecture with Flask

---

## Author

**Caroline Njogu**

Software Engineering Student • Product Designer • Founder @ Kavaro Agency

Building AI-powered digital products while documenting my software engineering journey.
