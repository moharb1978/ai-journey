def add_item(items):
    items.append("new")


def add_one(n):
    n = n + 1
    return n

#list:
fruits = ["apple","banana","cherry"]
fruits.append("orange")
fruits[0] = "mango"
print(fruits, len(fruits))

# tuple:

point = (10,20)
print(point[0])

# dict:
person = {"name": "Mohammad", "age": 48}
person["job"] = "Developer"
print(person["name"])
print(person)


my_list = ["a", "b"]
add_item(my_list)
print(my_list)

x = 5
add_one(x)
print(x)
y = add_one(x)
print(y)