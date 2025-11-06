from dataclasses import dataclass
from datetime import datetime
from typing import Callable, Optional
from random import randint

from main.backend.sql_connection import Databaseconnecter
from main.backend.constants import (
    SINGLE_EXERCISE_TABLE_NAME,
    WORKOUT_SESSIONS_TABLE_NAME,
)

EXAMPLE_USER_ID = 1  # Example user ID


@dataclass
class WorkoutSessionInput:
    workout_type: str
    duration_minutes: float


@dataclass
class ExerciseEntryInput:
    weight_used_kg: float
    sets: int
    reps_per_set: int


class UserInput:
    """
    Collects workout information from a user and persists it to the database.
    """

    def __init__(
        self,
        *,
        db_factory = Databaseconnecter,
        now_func: Callable = datetime.now,
        user_id: int = EXAMPLE_USER_ID,
        db_filename: str = "database.ini",
    ):
        self.db_factory = db_factory
        self.now = now_func
        self.user_id = user_id
        self.db_filename = db_filename


    def get_workout_type(self) -> str:
        value = input("Enter the type of workout (e.g., running, cycling, swimming): ")
        cleaned = value.strip().lower()
        if not cleaned:
            raise ValueError("Workout type cannot be empty.")
        return cleaned

    def get_excercise(self) -> str:
        value = input("Enter the specific exercise: ")
        cleaned = value.strip().lower()
        if not cleaned:
            raise ValueError("Exercise cannot be empty.")
        return cleaned

    def get_weight(self) -> float:
        raw = input("If applicable, enter the weight used in kg: ")
        try:
            return float(raw)
        except ValueError as e:
            raise ValueError("Weight must be a number.") from e

    def get_sets(self) -> int:
        raw = input("How many sets did you complete: ")
        try:
            value = int(raw)
        except ValueError as e:
            raise ValueError("Sets must be a whole number.") from e
        if value <= 0:
            raise ValueError("Sets must be greater than zero.")
        return value

    def get_workout_duration(self) -> float:
        raw = input("Enter the duration of the workout in minutes: ")
        try:
            value = float(raw)
        except ValueError as e:
            raise ValueError("Duration must be a number.") from e
        if value <= 0:
            raise ValueError("Duration must be greater than zero.")
        return value

    def get_reps(self) -> int:
        raw = input("How many reps did you complete: ")
        try:
            value = int(raw)
        except ValueError as e:
            raise ValueError("Reps must be a whole number.") from e
        if value <= 0:
            raise ValueError("Reps must be greater than zero.")
        return value


    def save_session_to_database(
        self, session: Optional[WorkoutSessionInput] = None
    ) -> int:
        session = session or WorkoutSessionInput(
            workout_type=self.get_workout_type(),
            duration_minutes=self.get_workout_duration(),
        )

        workout_query = (
            f"""
            INSERT INTO {WORKOUT_SESSIONS_TABLE_NAME} (user_id, workout_type, workout_date, duration)
            VALUES (%s, %s, %s, %s)
            RETURNING workout_id;
            """
        )

        params = (
            self.user_id,
            session.workout_type,
            self.now(),
            session.duration_minutes,
        )

        with self.db_factory(filename=self.db_filename) as conn:
            rows = conn.execute_fetch(workout_query, params)
        workout_id = rows[0][0]
        print(f"Workout saved with ID: {workout_id}")
        return workout_id

    def save_exercise_to_database(self, workout_id: int, exercise: ExerciseEntryInput) -> None:
        exercise_query = (
            f"""
            INSERT INTO {SINGLE_EXERCISE_TABLE_NAME} (exercise_id, workout_id, weight_used_kg, sets, reps_per_set)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING exercise_id;
            """
        )

        params = (
            randint(1, 2900),
            workout_id,
            exercise.weight_used_kg,
            exercise.sets,
            exercise.reps_per_set,
        )

        with self.db_factory(filename=self.db_filename) as conn:
            rows = conn.execute_fetch(exercise_query, params)
        exercise_id = rows[0][0] if rows else None
        print(f"Exercise saved with ID: {exercise_id}")

    def save_to_database(self) -> int:
        session = WorkoutSessionInput(
            workout_type=self.get_workout_type(),
            duration_minutes=self.get_workout_duration(),
        )
        workout_id = self.save_session_to_database(session)

        exercise = ExerciseEntryInput(
            weight_used_kg=self.get_weight(),
            sets=self.get_sets(),
            reps_per_set=self.get_reps(),
        )
        self.save_exercise_to_database(workout_id, exercise)
        return workout_id


if __name__ == "__main__":
    user_input = UserInput()
    user_input.save_to_database()
