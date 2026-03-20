def square_numbers(nums):
    result = []
    for i in nums:
        result.append(i * i)
    return result

def generator_square_numbers(nums):
    for i in nums:
        yield i*i
        
my_list = generator_square_numbers([1, 2, 3, 4, 5])

my_nums = square_numbers([i for i in range(1, 11)])
print(my_nums)

print(my_list, type(my_list), list(my_list))

# Decorators in Python are a powerful feature that let you modify or extend the behavior of functions or methods without changing 
# their actual code. They’re commonly used for logging, authentication, timing, caching, and more.

# A decorator is simply a function that takes another function as input, adds some functionality, and returns a new function.

# 👉 In short:
# Decorator = function that wraps another function



def my_decorator_1(func):
    def wrapper():
        print("Running before the function")
        func()
        print("Running after the function")
    return wrapper

def say_hello():
    print("Hello !!!")
    
say_hello()
    
say_hello = my_decorator_1(say_hello)

say_hello()

# A closure happens when a function remembers variables from its enclosing (outer) scope, even after that outer function has finished execution.

def outer_function():
    message = 'Message from outer function'
    def inner_function():
        print(message)
    return inner_function

my_func = outer_function() # here, inner function waiting to be executed

my_func()
my_func()
my_func()

'''
@my_decorator
def greet():
    print("Hello")

is syntactic sugar for greet = my_decorator(greet)
'''

# Basic decorator structure
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before the function runs")
        result = func(*args, **kwargs)
        print("After the function runs")
        return result
    return wrapper

@my_decorator
def say_hello():
    print("Hello")
    
say_hello()

# Logging
def log(func): # Step 1: log receives the original `adder` function
    def wrapper(*args, **kwargs): # Step 3: THIS gets called when you do adder(2,3)
        print(f"Calling the function {func.__name__} with {args}, {kwargs}")
        return func(*args, **kwargs) # Step 4: calls the real adder(2, 3)
    return wrapper # Step 2: log returns wrapper (adder is now wrapper) -- due to closures and first class object behaviour

@log
def adder(a, b):
    return a + b

adder(2, 3)

'''
Timeline:
1. `log(adder)` is called → `func` = the real adder
2. `log` returns `wrapper` → now `adder` points to `wrapper`
3. You call `adder(2, 3)` → actually calls `wrapper(2, 3)` → `args = (2, 3)`
4. Inside wrapper, `func(2, 3)` calls the **real** adder
### The "aha" moment
The outer `log` function doesn't need to know the args. It just hands you back `wrapper` and steps away. When **you** later call `adder(2, 3)`, you're directly feeding `2, 3` into `wrapper` as its own arguments.
Think of it like a **middleman swap**:
```
Before decoration:   you → adder
After decoration:    you → wrapper → adder
'''

# Performance measurement
from time import perf_counter

def timer(func):
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {perf_counter() - start}")
        return result
    return wrapper

@timer
def greeter(input):
    print(f"Hello {input}")
    
greeter("Sai Puneeth")


def require_auth(func):
    def wrapper(user, *args, **kwargs):
        if not user.get("is_authenticated"):
            raise PermissionError("Not Authenticated")
        return func(user, *args, **kwargs)
    return wrapper


#Memoization
def cache(func):
    memo = {}
    def wrapper(*args):
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]
    return wrapper



# Preserving metadata with functools.wraps
# Without @wraps, original function loses its original name and docstrings

from functools import wraps
def my_decorator_v3(func):
    @wraps(func)  # Preserves __name__, __doc__ etc
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


# To pass arguments in a decorator, we need an extra level of nesting

def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(10)
def welcome(name):
    print(f"A very warm welcome to {name}")
    
welcome("Sai Puneeth Balaji")


# @decorator_a
# @decorator_b
# def my_func():
#     pass

# # Equivalent to: my_func = decorator_a(decorator_b(my_func))


# Class based decorators

class CountNumberCalls:
    def __init__(self, func):
        self.func = func
        self.count = 0
    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"Call #{self.count}")
        return self.func(*args, **kwargs)
    
@CountNumberCalls
def hello():
    print("Hello")
    
hello()
hello()
hello()
hello()



def prefix_decorator(prefix):
    def decorator_function(original_function):
        @wraps(original_function) # without this line display func displays wrapper_function as func.__name__, we can preserve metadata using this wraps from functools as a extra decorator on wrapper_function
        def wrapper_function(*args, **kwargs):
            print(prefix, 'Executed before {}'.format(original_function.__name__))
            result = original_function(*args, **kwargs)
            print(prefix, 'Executed after {}'.format(original_function.__name__))
            return result
        return wrapper_function
    return decorator_function


@prefix_decorator("LOGGER")
def display_info(name, age):
    print(f'{display_info.__name__} ran with arguments {name} & {age}')
    
display_info("Sai Puneeth Balaji", 21)


def my_logger(original_function):
    import logging
    logging.basicConfig(filename='{}.log'.format(original_function.__name__), level=logging.INFO)
    def wrapper(*args, **kwargs):
        logging.info('Ran with args: {} and kwargs: {}'.format(args, kwargs))
        return original_function(*args, **kwargs)
    return wrapper

def my_timer(original_function):
    import time
    def wrapper(*args, **kwargs):
        t1 = time.time()
        result = original_function(*args, **kwargs)
        t2 = time.time() - t1
        print('{} ran in {} seconds'.format(original_function.__name__, t2))
        return result
    return wrapper


@my_logger
@my_timer
def display_info(name, age):
    print(f'display_info ran with arguments ({name}, {age})')
    
display_info('Sai Puneeth Balaji', 21)