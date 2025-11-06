DROP TABLE IF EXISTS workouts;

CREATE TABLE workouts (
    workout_id   SERIAL PRIMARY KEY,
    user_id      INT NOT NULL,
    workout_type TEXT NOT NULL,
    workout_date DATE NOT NULL,
    duration     INT,
    notes        TEXT
);




