import itertools
import operator
# Library of some of the most used iterators

counter = itertools.count()
# returns an iterator that starts count at 0, goes on forever
print(next(counter)) # -- 0

data = [100, 200, 300, 400]
daily_data = zip(itertools.count(start = 10, step = 5), data)
print(list(daily_data))

random_data = list(itertools.zip_longest(range(10), data))
print(random_data)

cycler = itertools.cycle(["One", "Two", "Three"])
cycle_data = list(zip(cycler, data))
print(cycle_data)

repeater = itertools.repeat(10)
print(next(repeater))
print(next(repeater))
print(next(repeater))
print(next(repeater))
print(next(repeater))

powered_number_list = list(itertools.starmap(pow, [(10,2), (3, 10), (4, 5)]))
print(powered_number_list)


letters = ['a', 'b', 'c', 'd']
numbers = [3, 4, 5, 6, 7]
names = ['Sai', 'Puneeth', 'Balaji']

result_combination = itertools.combinations(letters, 2)
print(list(result_combination))

result_permutation = itertools.permutations(letters, 2) # when order matters
print(list(result_permutation))

combined = itertools.chain(letters, numbers, names)
for item in combined:
    print(item)
    
multiplied_result = itertools.accumulate(numbers, operator.mul)
for item in multiplied_result:
    print(item)
    
def add_employee(emp, emp_list = []):
    emp_list.append(emp)
    print(emp_list)

# Default args are created and evaluated once at the start of the function, not noticable by immutable types but noticeable with mutable types
emps = ['John', 'Jane']
for emp in emps:
    print(add_employee.__defaults__)
    add_employee(emp)
    
def add_employee_fixed(emp, emp_list = None):
    if emp_list is None:
        emp_list = []
    emp_list.append(emp)
    print(emp_list)
    
emps = ['John', 'Jane']
for emp in emps:
    print(add_employee_fixed.__defaults__)
    add_employee_fixed(emp)