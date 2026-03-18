import random

random_integer = random.randint(1, 100)
print(random_integer)

greetings = ['Hello', 'Hi', 'Namaste', 'Howdy', 'Hola', 'Hey']
print(f'{random.choice(greetings)}, Everyone for the {random_integer}{"st" if random_integer % 10 == 1 else "th"} time')