def count_numbers_greater_than_10(numbers):
    count = 0 
    for num in  numbers:
        if num > 10:
            count +=1
    return count 
result = count_numbers_greater_than_10([5, 12, 8, 15, 20, 3])
print(result)
