from datetime import date, timedelta

from app import create_app, db
from app.models import Workout, Exercise, WorkoutExercise

app = create_app()

with app.app_context():
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    db.session.commit()

    print("Seeding exercises...")
    push_up = Exercise(name="Push Up", category="strength", equipment_needed=False)
    squat = Exercise(name="Squat", category="strength", equipment_needed=False)
    deadlift = Exercise(name="Deadlift", category="strength", equipment_needed=True)
    plank = Exercise(name="Plank", category="flexibility", equipment_needed=False)
    running = Exercise(name="Running", category="cardio", equipment_needed=False)

    db.session.add_all([push_up, squat, deadlift, plank, running])
    db.session.commit()

    print("Seeding workouts...")
    leg_day = Workout(date=date.today(), notes="Focus on lower body strength")
    cardio_day = Workout(
        date=date.today() - timedelta(days=1), notes="Endurance session"
    )
    full_body = Workout(date=date.today() - timedelta(days=3))

    db.session.add_all([leg_day, cardio_day, full_body])
    db.session.commit()

    print("Linking exercises to workouts...")
    links = [
        WorkoutExercise(workout_id=leg_day.id, exercise_id=squat.id, sets=4, reps=10),
        WorkoutExercise(
            workout_id=leg_day.id, exercise_id=deadlift.id, sets=3, reps=8
        ),
        WorkoutExercise(
            workout_id=cardio_day.id, exercise_id=running.id, duration_seconds=1800
        ),
        WorkoutExercise(
            workout_id=cardio_day.id, exercise_id=plank.id, duration_seconds=60
        ),
        WorkoutExercise(
            workout_id=full_body.id, exercise_id=push_up.id, sets=3, reps=15
        ),
        WorkoutExercise(
            workout_id=full_body.id, exercise_id=squat.id, sets=3, reps=12
        ),
    ]
    db.session.add_all(links)
    db.session.commit()

    print("Done seeding!")
