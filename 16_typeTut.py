# Type hints tell us what we expect something to be
# Type checking is static code analysis that makes sure that we are sticking to our types before the code is run
# Data validation -- happens at runtime to check that is the data meets our requirements

def create_user(first_name:str , last_name:str , age: int) -> dict:
    email:str = f'{first_name.replace(" ", "").lower()}_{last_name.lower()}@gmail.com'
    
    return {
        "first_name" : first_name,
        "last_name" : last_name,
        "email" : email,
        "age" : age
    }
    
user_dict: dict = create_user("Sai Puneth", "Balaji", 21)
print(user_dict)