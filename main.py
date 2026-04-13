import os.path

from psycopg import connect

from CustomModules.StoredQueries import top_10_1990s_names, count_rows, show_first_10_rows, rose_count_over_time, \
    average_name_count, THE_MOST_AVERAGE_BABY_NAME

# Making sure the user has actually made the combine.csv file.
csv_path = "./Docker/combine.csv"
if not os.path.exists(csv_path) and not os.path.isfile(csv_path):
    print("Please ensure you have the COMBINED csv in Docker/combine.csv")
    print("If you do not have this file, please generate it as follows.")
    print("Download the dataset from the following link: https://www.ssa.gov/oact/babynames/state/namesbystate.zip")
    print("Put all the CSV files inside that Zip into Data/OriginalData")
    print("Then run combine-csv.py")
    print("While you're there, make sure to run 'docker compose up -d' to make the container with that new CSV.")
    print("The script will now exit.")
    exit(0)

with (connect("dbname=maindb user=postgres password=password host=localhost port=5432") as conn):

    # Open a cursor to perform database operations
    with conn.cursor() as cur:
        # Get the total row count and print it out.
        count_rows(cur)

        # Show the first 10 rows.
        show_first_10_rows(cur)

        # Visualize the top 10 1990's names.
        top_10_1990s_names(cur)

        rose_count_over_time(cur)

        average_name_count(cur)

        #FINALLY THE MOST AVERAGE BABY NAME EVER
        THE_MOST_AVERAGE_BABY_NAME(cur)