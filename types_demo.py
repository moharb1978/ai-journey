name = "Mohammad"
age = 7
height = 1.75
is_learning = True

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_learning, type(is_learning))

print(f"{name} is {age} years old")

if age < 18:
    print("Minor")
elif age < 60:
    print("Adult")
else:
    print("Senior")