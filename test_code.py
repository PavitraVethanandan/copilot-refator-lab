from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_values():
    assert bubble_sort([5, 1, 4, 2, 8]) == [1, 2, 4, 5, 8]


def test_bubble_sort_handles_empty_and_sorted_lists():
    assert bubble_sort([]) == []
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]


def test_bubble_sort_handles_duplicates():
    assert bubble_sort([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3]


def test_bubble_sort_does_not_modify_original_list():
    values = [3, 2, 1]

    result = bubble_sort(values)

    assert result == [1, 2, 3]
    assert values == [3, 2, 1]


def test_sum_of_squares():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_with_negative_numbers():
    assert sum_of_squares([-2, -1, 0, 3]) == 14


def test_sum_of_squares_accepts_an_iterable():
    assert sum_of_squares(number for number in range(4)) == 14



def test_sum_of_squares_empty_iterable():
    assert sum_of_squares([]) == 0
