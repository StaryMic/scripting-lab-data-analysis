# Stolen from https://stackoverflow.com/questions/12141150/from-list-of-integers-get-number-closest-to-a-given-value#12141207
def closest(in_list, value):
    return min(in_list, key=lambda x: abs(x - value))