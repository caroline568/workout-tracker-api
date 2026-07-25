from marshmallow import Schema, fields, validate


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True, validate=validate.Length(min=1, max=100)
    )
    category = fields.Str(
        required=True,
        validate=validate.OneOf(
            ["strength", "cardio", "flexibility", "balance"]
        ),
    )
    equipment_needed = fields.Bool(load_default=False)


class ExerciseSummarySchema(Schema):
    """Lightweight exercise view used when nested inside a workout."""

    id = fields.Int(dump_only=True)
    name = fields.Str()
    category = fields.Str()
    equipment_needed = fields.Bool()


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(
        required=False, allow_none=True, validate=validate.Range(min=1)
    )
    reps = fields.Int(
        required=False, allow_none=True, validate=validate.Range(min=1)
    )
    duration_seconds = fields.Int(
        required=False, allow_none=True, validate=validate.Range(min=1)
    )
    exercise = fields.Nested(ExerciseSummarySchema, dump_only=True)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    notes = fields.Str(
        required=False, allow_none=True, validate=validate.Length(max=255)
    )
    workout_exercises = fields.Nested(
        WorkoutExerciseSchema, many=True, dump_only=True
    )


class WorkoutSummarySchema(Schema):
    """Lightweight workout view used for list endpoints."""

    id = fields.Int(dump_only=True)
    date = fields.Date()
    notes = fields.Str()


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSummarySchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
