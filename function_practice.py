def get_positive_numbers(numbers):
    positive_numbers = []
    for num in numbers:
        if num > 0:
            positive_numbers.append(num)
    return positive_numbers
print(get_positive_numbers([-3, 0, 4, -1, 7, 2]))