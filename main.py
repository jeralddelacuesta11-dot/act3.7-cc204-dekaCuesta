from algorithms.bubble_sort import bubble_sort


def get_unique_letters(full_name):
    """Return unique alphabetic characters in first-appearance order."""
    unique_letters = []

    for character in full_name.upper():
        if character.isalpha() and character not in unique_letters:
            unique_letters.append(character)

    return unique_letters


def main():
    full_name = "JERALD DELA CUESTA"

    unsorted_array = get_unique_letters(full_name)
    sorted_array = bubble_sort(unsorted_array.copy())

    print("=" * 45)
    print("ASSESSMENT 3.7: SORTING ALGORITHMS")
    print("Name:", full_name)
    print("=" * 45)
    print("Unsorted Array:", unsorted_array)
    print("Sorted Array:  ", sorted_array)
    print("=" * 45)


if __name__ == "__main__":
    main()
