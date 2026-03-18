message = 'Hello World'
sliced_message = message[0:5]
print(message, sliced_message)
print(sliced_message == message)
print(sliced_message.lower())
print(sliced_message.count("l"))

new_message = message.replace("World", "Universe")
print(new_message)
# print(help(str))

import functools

courses = ['History', 'Math', 'Physics', 'CompSci']
additional_courses = ['Art', 'Fashion']
print(courses)
courses.extend(additional_courses)
print(courses)
courses.reverse()
print(courses)

def compare_str(item1, item2):
    if len(item1) == len(item2):
        return 0
    elif len(item1) < len(item2):
        return -1
    else:
        return 1

# functools.cmp_to_key is used when comparator needs 2 keys for sorting and not just one paramter
sorted_courses = sorted(courses, key=functools.cmp_to_key(compare_str)) # .sort for performing operation on same, sorted() gives a copy
print(sorted_courses)

for index, value in enumerate(sorted_courses):
    print(index, "->", value)
    
student_data = {
    'name' : 'John',
    'age' : 25,
    'courses' : ['Math', 'Physics']
}

print(student_data)

# extended_data = {
#     **student_data,
#     'regNo' : '22BCE1478'
# }

# print(extended_data)

print(type(student_data.values()))

for item, value in student_data.items():
    print(item, "->" , value)

def student_info(*args, **kwargs):
    print(f"Args are -- {args}")
    print(f"Kwargs are {kwargs}")
    
student_info(*courses, **student_data)

month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def days_in_month(year, month):
    if not 1 <= month <= 12:
        return "Invalid Month"
    if month == 2 and is_leap_year(year):
        return 29
    return month_days[month]

# Scope -- LEGB -- Local, Enclosing, Global, Builtins
# Remember about global, nonlocal keywords

def outer_function():
    x = 'outer x'
    def inner_function():
        x = 'inner x'
        print(x)
    inner_function()
    print(x)
    

list_comprehension_example = [i*i for i in [n for n in range(1, 26)]]
print(list_comprehension_example)

tuple_example = (10, 14, 41, 32, 23, 55, 13, 10, 52, 97, 69)
print(sorted(tuple_example, reverse=True)) #only sorted works on tuple, not sort cause tuple can't be mutated


nameList = ["Sai", "Puneeth", "Balaji"]
joinedNameList = "###".join(nameList)
print(joinedNameList, nameList)

numbers = [i for i in range(1,6)]
count = 2
if count > 3:
    print(f"List has {count} elements")
    
if (count := len(numbers)) > 3: # Similar to count = len(numbers), if(count) > 3
    print(f"List has {count} elements")
    
fruits = ['apple', 'banana', 'cherry', 'dragonfruit']
print(fruits)
print(*fruits, len(fruits))
fruits.insert(2, 'watermelon')
print(fruits)
for i in range(len(fruits)):
    print(fruits[i])

numsList = [100, 50, 65, 82, 23]
def customComparator(currentNumber):
    return abs(currentNumber - 50)

numsList.sort(key = customComparator)
print(numsList)

numsTuple = (1, 2, 3, 4, 5)
print(type(numsTuple))
print(len(numsTuple))

fruits = ("apple", "mango", "papaya", "pineapple", "cherry", "apple")

(green, *tropic, red) = fruits

print(green)
print(tropic, type(tropic))
print(red)

for item in range(len(fruits)):
    if item != len(fruits) - 1:
        print(fruits[item], end = " ")
    else:
        print(fruits[item])
    
print(fruits.count("apple"))


fruitSet = {"apple", "mango", "papaya", "pineapple", "cherry"}
for item in fruitSet:
    print(item, end = " ")
print()

print("banana" in fruitSet)
fruitSet.add("dragonfruit")
print(*fruitSet)

tropical = {"pineapple", "mango", "papaya"}
fruitSet.update(tropical)
print(*fruitSet)

# If not present remove raises an error - use .discard
fruitSet.discard("mango")
print(*fruitSet)

frozenFruitSet = frozenset(fruitSet)
print(*frozenFruitSet)