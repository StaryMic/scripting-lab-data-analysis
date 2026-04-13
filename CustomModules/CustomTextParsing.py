# THIS HAS TO PARSE 33K NAMES
import statistics
import string

from CustomModules.ClosestValueFunction import closest


def accumulate_letters_by_position(name_length: int, db_rows):
    # Coerce python into treating name_length as an int.
    name_length = int(name_length)

    # Initialize a dictionary with the amount of positions needed for the final name.
    letter_count_position_list = dict.fromkeys([*range(6)])
    for positional_key in letter_count_position_list:
        letter_count_position_list[positional_key] = dict.fromkeys(string.ascii_lowercase, 0)

    for row in db_rows:
        # Store the amount of times a baby is named that name.
        # This is used to multiply the final number values
        name_count = row[1]

        # Store the name and limit it to the length above.
        # List comprehension is cool af
        name = str(row[0][:name_length]).lower()

        # Loop through all the letters and store their value in the letter list.
        for i in range(len(name)):
            # Put the letter in the right place in the positional list.
            # with the proper multiplier
            letter_count_position_list[i][name[i]] += (1 * name_count)

    return letter_count_position_list

def create_the_most_average_baby_name_ever_conceived_of(positional_letter_dict : dict[int, dict[str, int]]):
    # Create a list which holds the final values for the baby name.
    ultimate_baby_name_letters = []

    # Loop through the positions in the dictionary
    for i in range(len(positional_letter_dict)):
        # Compute the average of all letter count in the dictionary
        average = statistics.mean(positional_letter_dict[i].values())

        # Get the number with the closest distance to the average
        closest_value = closest(list(positional_letter_dict[i].values()), average)

        # invert the dictionary to make lookups nicer
        inv_dict = {v: k for k, v in positional_letter_dict[i].items()}

        # Get the letter from the inverted dict and put it in the final name list.
        ultimate_baby_name_letters += inv_dict[closest_value]


    # Finally, print out the ULTIMATE BABY NAME
    final_name = ''.join(ultimate_baby_name_letters)
    return final_name
