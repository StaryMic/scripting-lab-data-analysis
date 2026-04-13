import glob

# get all the files in "Data/OriginalData"
all_csv_files = glob.glob("./Data/OriginalData/*.CSV")
# State the headers to be injected at the top of the file.
csv_headers = "State,Sex,Year,Name,Count"

with open("Docker/combine.csv", 'w') as final_csv:
    final_csv.write(csv_headers)
    final_csv.write("\n")
    for csv_file in all_csv_files:
        with open(csv_file, 'r') as csv_file:
            lines = csv_file.readlines()
            final_csv.writelines(lines)