def bubble_sort(array):
    """
    Sort an array in ascending alphabetical order using Bubble Sort.

    The function returns a new sorted list and does not modify
    the original list passed to it.
    """
    sorted_array = array.copy()
    size = len(sorted_array)

    for i in range(size):
        swapped = False

        for j in range(0, size - i - 1):
            if sorted_array[j] > sorted_array[j + 1]:
                sorted_array[j], sorted_array[j + 1] = (
                    sorted_array[j + 1],
                    sorted_array[j],
                )
                swapped = True

        if not swapped:
            break

    return sorted_array
