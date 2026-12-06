def second_largest(numbers):
    """Return the second-largest unique number from a list."""
    unique_numbers = set(numbers)

    if len(unique_numbers) < 2:
        raise ValueError("The list must contain at least two distinct numbers.")

    unique_numbers.remove(max(unique_numbers))
    return max(unique_numbers)


numbers = [10, 20, 5, 40, 30, 40]

print("Second-largest number:", second_largest(numbers))
