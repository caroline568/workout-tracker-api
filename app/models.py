from datetime import date as date_cls

from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.orm import validates

from app import db


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=date_cls.today)
    notes = db.Column(db.String(255))

    # A workout has many exercises through the WorkoutExercise join model.
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan",
    )
    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        viewonly=True,
    )

    # ---- Model-level validations ----
    @validates("notes")
    def validate_notes(self, key, value):
        if value is not None and len(value.strip()) == 0:
            raise ValueError("notes cannot be an empty string")
        return value

    @validates("date")
    def validate_date(self, key, value):
        if value is None:
            raise ValueError("date is required")
        return value

    def __repr__(self):
        return f"<Workout id={self.id} date={self.date}>"


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan",
    )
    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=True,
    )

    VALID_CATEGORIES = {"strength", "cardio", "flexibility", "balance"}

    # ---- Model-level validations ----
    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("name cannot be empty")
        return value.strip()

    @validates("category")
    def validate_category(self, key, value):
        if value not in self.VALID_CATEGORIES:
            raise ValueError(
                f"category must be one of {sorted(self.VALID_CATEGORIES)}"
            )
        return value

    def __repr__(self):
        return f"<Exercise id={self.id} name={self.name}>"


class WorkoutExercise(db.Model):
    """Association object linking a Workout and an Exercise, carrying the
    performance details (sets/reps or duration) for that pairing."""

    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)

    sets = db.Column(db.Integer)
    reps = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    __table_args__ = (
        UniqueConstraint(
            "workout_id", "exercise_id", name="uq_workout_exercise_pair"
        ),
        CheckConstraint("sets IS NULL OR sets > 0", name="ck_sets_positive"),
        CheckConstraint("reps IS NULL OR reps > 0", name="ck_reps_positive"),
        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds > 0",
            name="ck_duration_positive",
        ),
    )

    # ---- Model-level validations ----
    @validates("sets", "reps", "duration_seconds")
    def validate_positive(self, key, value):
        if value is not None and value <= 0:
            raise ValueError(f"{key} must be a positive integer")
        return value

    def __repr__(self):
        return (
            f"<WorkoutExercise workout_id={self.workout_id} "
            f"exercise_id={self.exercise_id}>"
        )
