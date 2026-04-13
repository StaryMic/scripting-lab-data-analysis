import numpy as np
from matplotlib import pyplot as plt

from CustomModules.CustomTextParsing import accumulate_letters_by_position, \
    create_the_most_average_baby_name_ever_conceived_of
from CustomModules.RunQuery import run_query
from CustomModules.fancy_print import fancy_print_rows

all_headers = ["ID", "State", "Sex", "Year", "Name", "Count"]

def count_rows(cur):
    print("Printing the number of rows in the table")
    result = run_query(cur, """
                       SELECT COUNT (*) from baby_names
                            """)
    print(str(result[0][0]) + " Rows.") # Print the count.

def show_first_10_rows(cur):
    print("Printing the first 10 rows in the table")
    result = run_query(cur, """
    SELECT * from baby_names
        LIMIT 10""")
    fancy_print_rows(result, all_headers)

def top_10_1990s_names(cur):
    print("Printing the 10 most popular names from the 1990's")
    result = run_query(cur, """
                            SELECT state, sex, name, sum(count)
                            FROM baby_names
                            WHERE year = 1990
                            GROUP BY id
                            ORDER BY sum(count) DESC
                            LIMIT 10;
                            """)

    # Put the data into 2 lists for easier handling.
    name_data = []
    count_data = []
    for row in result:
        name_data.append(row[2])
        count_data.append(row[3])

    # Visualize data.
    fig = plt.figure()
    fig.suptitle("Top 10 most popular baby names from the 1990's")
    plt.bar(name_data, count_data, width=0.75, align='center')
    plt.xticks(rotation=-45)
    plt.show()

def rose_count_over_time(cur):
    result = run_query(cur, """
                            SELECT year, sum(count)
                            FROM baby_names
                            WHERE name = 'Rose'
                            GROUP BY year;
                            """)

    fig, ax = plt.subplots()
    fig.suptitle('Babies named Rose from 1910 - 2024')
    x = np.linspace(1910,2024, 115)
    y = [row[1] for row in result]
    ax.plot(x,y)
    plt.show()

def average_name_count(cur):
    # Get the average count per name.
    result = run_query(cur, """
    SELECT name, AVG(count) as average_per_year FROM baby_names
        GROUP BY name
        ORDER BY average_per_year DESC
        LIMIT 50;
    """)

    fancy_print_rows(result, ["Name", "Average babies named per year"])

def THE_MOST_AVERAGE_BABY_NAME(cur):
    # First get the final length of the average baby name.
    average_length = run_query(cur, """
    SELECT ceil(AVG(character_length(name))) as average_length FROM baby_names
    """)

    # Next we need ALL the names so we can average out the amount of each character.
    all_names = run_query(cur, """
    SELECT DISTINCT name, sum(count) from baby_names
        GROUP BY name;
    """)

    baby_data = accumulate_letters_by_position(average_length[0][0], all_names)
    FINAL_BABY_NAME = create_the_most_average_baby_name_ever_conceived_of(baby_data)

    print(f"THE MOST AVERAGE BABY NAME IS: {FINAL_BABY_NAME}")
