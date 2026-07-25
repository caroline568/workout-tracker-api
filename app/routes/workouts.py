from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import Workout, Exercise, WorkoutExercise
from app.schemas import (
    workout_schema,
    workouts_schema,
    workout_exercise_schema,
)

workouts_bp = Blueprint("workouts", __name__, url_prefix="/workouts")


@workouts_bp.route("", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify(workouts_schema.dump(workouts)), 200


@workouts_bp.route("/<int:workout_id>", methods=["GET"])
def get_workout(workout_id):
    workout = db.session.get(Workout, workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found"}), 404
    return jsonify(workout_schema.dump(workout)), 200


@workouts_bp.route("", methods=["POST"])
def create_workout():
    json_data = request.get_json(silent=True) or {}
    try:
        data = workout_schema.load(json_data, partial=("id",))
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    workout = Workout(date=data["date"], notes=data.get("notes"))

    try:
        db.session.add(workout)
        db.session.commit()
    except (IntegrityError, ValueError) as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    return jsonify(workout_schema.dump(workout)), 201


@workouts_bp.route("/<int:workout_id>", methods=["DELETE"])
def delete_workout(workout_id):
    workout = db.session.get(Workout, workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()
    return jsonify({}), 204


@workouts_bp.route("/<int:workout_id>/exercises", methods=["POST"])
def add_exercise_to_workout(workout_id):
    workout = db.session.get(Workout, workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    json_data = request.get_json(silent=True) or {}
    try:
        data = workout_exercise_schema.load(json_data)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    exercise = db.session.get(Exercise, data["exercise_id"])
    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    if not any([data.get("sets"), data.get("reps"), data.get("duration_seconds")]):
        return jsonify(
            {"error": "Provide at least one of sets, reps, or duration_seconds"}
        ), 400

    link = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        sets=data.get("sets"),
        reps=data.get("reps"),
        duration_seconds=data.get("duration_seconds"),
    )

    try:
        db.session.add(link)
        db.session.commit()
    except (IntegrityError, ValueError) as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    return jsonify(workout_schema.dump(workout)), 201
