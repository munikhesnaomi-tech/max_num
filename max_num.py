
numbers = [3, 5, 2, 8, 1, 4]

def max_number(numbers):
    if not numbers:
        return None

    current_number = numbers[0]
    for num in numbers:
        if num > current_number:
            current_number = num

    return current_number

print(max_number(numbers)) 
