from collections import namedtuple

color = (55, 155, 255) # RGB Values

print(color[0]) # Pretty Vague without knowing what color[i] refers to

# Dictonary impl
color2 = {
    "red" : 55,
    "green" : 155,
    "blue" : 255
}

# Extra typing in dict, if we wanted to add more values in more than one place


Color = namedtuple('Color', ['red', 'green', 'blue'])

color3 = Color(55, 155, 255) # Can be accessed using dot notation
print(color3.red, type(color3).mro())