def bubble_sort(values):
    # Refactored: this implementation includes an early-exit optimization.
    """Return a sorted copy of the given list using bubble sort."""
    result = values.copy()

    for i in range(len(result)):
        swapped = False

        for j in range(len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of all numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)
