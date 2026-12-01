def is_it_possible(field):
    x_count = field.count('X')
    o_count = field.count('0')
​
    if not _counts_valid(x_count, o_count):
        return False
​
    x_wins = _has_win(field, 'X')
    o_wins = _has_win(field, '0')
​
    if x_wins and o_wins:
        return False
    if x_wins and x_count != o_count + 1:
        return False
    if o_wins and x_count != o_count:
        return False
    return True
​
​
def _counts_valid(x_count, o_count):
    return x_count == o_count or x_count == o_count + 1
​
​
def _has_win(field, symbol):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in lines:
        if field[a] == field[b] == field[c] == symbol:
            return True
    return False