def fancy_print_rows(rows: list[tuple], headers: list[str]):
    for header in headers:
        print(header, end=" | ")
    print() # Add some space between.
    for row in rows:
        for data in row:
            print(data, end=" | ")
        print()