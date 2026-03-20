name: str = "Sai Puneeth Balaji"
age: int = 21

def create_user(first_name: str, last_name: str, age: int | None = None) -> dict[str, str | int | None] : # age can be int type or none type so union 
    email:str = f'{first_name.replace(" ", "").lower()}_{last_name.lower()}@gmail.com'
    
    return {
        "first_name" : first_name,
        "last_name" : last_name,
        "email" : email,
        "age" : age
    }

user_dict: dict = create_user("Killua", "Zoldyck")
print(user_dict)

# Type alias -- basically creating a new name for an existing type

# can be used as def create_user(first_name: str, last_name: str, age: int | None = None) -> User

type RGB = tuple[int, int, int]
User = dict[str, str | int | RGB | None]

def create_user_1(
    first_name: str,
    last_name: str,
    age: int | None = None,
    fav_color: RGB | None = None
) -> User:
    email:str = f'{first_name.replace(" ", "").lower()}_{last_name.lower()}@gmail.com'
    return {
        "first_name" : first_name,
        "last_name" : last_name,
        "email" : email,
        "age" : age,
        "fav_color" : fav_color
    }

from typing import NewType, TypedDict

RGB = NewType("RGB", tuple[int, int, int])
HSL = NewType("HSL", tuple[int, int, int])

user1 = create_user_1("Kil", "Zoldyck", 21, RGB((200, 200, 200)))
print(user1)

# Type Dict for specified types for specific fields

class User(TypedDict):
    first_name: str
    last_name: str
    email: str
    age: int | None
    fav_color: RGB | None
    
from dataclasses import dataclass

@dataclass
class SampleUser:
    first_name: str
    last_name: str
    email: str
    age: int | None = None
    fav_color: RGB | None = None
    
# wehn returning a SampleUser data, we need to actually return an instance of the SampleUser dataclass
'''
    return SampleUser(
        first_name = first_name,
        last_name = last_name,
        email = email,
        age = age,
        fav_color = fav_color
    )
'''

from typing import Any, TypeVar
import random

def random_choice(items: list[Any]) -> Any: # here any causes a problem, input may be of one type and output any other type and 
    # checkers would never catch it because Any defaults to any type
    return random.choice(items)

# So to solve the above problem we use TypeVar

T = TypeVar("T")
def random_choice_1(items: list[T]) -> T: 
    return random.choice(items)

def random_choice_2[T](items: list[T]) -> T:
    return random.choice(items) # no need of extra line typevar here

