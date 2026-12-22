def average(numbers):
    if len(numbers) == 0:
        return None
    list_sum = 0
    for number in numbers:
        list_sum = list_sum + number
    return list_sum / len(numbers)


print(average([10, 20, 30]))
print(average([]))