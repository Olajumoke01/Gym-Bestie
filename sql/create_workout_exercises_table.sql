
DROP TABLE IF EXISTS workout_exercises;

CREATE TABLE workout_exercises (
    id      SERIAL PRIMARY KEY,
    exercise_id    INT REFERENCES gym_exercise_data(id) ON DELETE SET NULL,
    workout_id     INT REFERENCES workouts(workout_id) ON DELETE CASCADE,
    weight_used_kg NUMERIC(6,2),
    sets           INT,
    reps_per_set   INT
);