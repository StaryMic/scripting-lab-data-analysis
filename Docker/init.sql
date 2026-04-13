CREATE TABLE baby_names(
    id SERIAL,
    state CHAR(2),
    sex CHAR(1),
    year INT,
    name TEXT,
    count INT,
    PRIMARY KEY (id)
);

COPY baby_names(state, sex, year, name, count)
FROM '/setup/data.csv'
DELIMITER ','
CSV HEADER;

-- Create simpler tables for my damn sanity.
CREATE TABLE male_names AS
SELECT *
FROM baby_names
WHERE sex = 'M';

CREATE TABLE female_names AS
SELECT *
FROM baby_names
WHERE sex = 'F';

-- Not actually sure this is working because this all is a massive pain in the ass.
CREATE TABLE sexless_babynames AS
    SELECT id, year, name, state, sum(count) as count FROM baby_names
GROUP BY sex, name, state, year, id
ORDER BY id;