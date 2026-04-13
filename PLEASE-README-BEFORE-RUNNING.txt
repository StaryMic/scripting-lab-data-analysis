This python project requires a Docker Postgreql container to make querying data less intensive on the main PC and to speed it up.
I have included the dockerfile to hopefully make it easy to run this.

PSQL Username: postgres
PSQL Password: password
DB: maindb

Please note: The data needs to be put under Docker/combine.csv for the database to initialize and for this project to work.
https://www.ssa.gov/oact/babynames/state/namesbystate.zip

On top of that, the CSV needs to be combined and given the proper headers.

State,Sex,Year,Name,Count

The data files cannot be transferred through D2L because of this. Very fun to deal with, I know.