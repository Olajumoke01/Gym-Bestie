DROP TABLE IF EXISTS gym_exercise_data;

CREATE TABLE gym_exercise_data (
    id INT,
    title TEXT,
    description TEXT,
    type TEXT,
    body_part TEXT,
    equipment TEXT,
    level TEXT,
    rating FLOAT,
    rating_desc TEXT
);

COPY gym_exercise_data
FROM '/tmp/megaGymDataset.csv'
DELIMITER ','
CSV HEADER
QUOTE '"';




