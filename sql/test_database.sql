CREATE TABLE IF NOT EXISTS test_gym_data (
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

COPY test_gym_data
FROM PROGRAM 'head -n 101 /tmp/megaGymDataset.csv'
-- Program -> runs the shell command on the database server and the results will be the data
WITH (FORMAT csv, HEADER true, DELIMITER ',', QUOTE '"');
