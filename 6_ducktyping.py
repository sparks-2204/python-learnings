# Duck typing - if it walks like a duck, quacks like a duck , then it must be a duck

class Duck:
    def quack(self):
        print("Quack, Quack")
    def fly(self):
        print("Flap, Flap")
        
class Person:
    def quack(self):
        print("I'm quacking like a duck")
    def fly(self):
        print("I'm flying like a duck")
        
def quack_and_fly(thing): # Non pythonic -- not duck typed
    if isinstance(thing, Duck):
        thing.quack()
        thing.fly()
    else:
        print("This has to be a duck")
        

# Look before you leap -- non pythonic -- check before it exists or not
def quack_and_fly_v2(thing):
    if hasattr(thing, 'quack'):
        if callable(thing.quack):
            thing.quack()
    if hasattr(thing, 'fly'):
        if callable(thing.fly):
            thing.fly()

# Easier to ask for forgiveness than permission -- EAFP -- do first, if doesn't work, then ask forgiveness
def quack_and_fly_v3(thing):
    try:
        thing.quack()
        thing.fly()
        thing.bark()
    except AttributeError as e:
        print(e)



d = Duck()
quack_and_fly(d)

p = Person()
quack_and_fly(p)


person = {
    'name' : 'Jess',
    'age' : 23,
    'job' : 'ML Researcher'
}

# LBYL
if 'name' in person and 'age' in person and 'job' in person:
    print(f"I'm {person['name']}. I'm {person['age']} and I'm working as a {person['job']}")
else:
    print("Missing some keys")
    
    
# EAFP -- Pythonic
try:
    print("I'm {name}. I'm {age} and I'm working as a {job}".format(**person))
except KeyError as e:
    print(f"Missing {e} key")