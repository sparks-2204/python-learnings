with open('random_rough.txt', 'r') as file:
    text = file.read()
    
print(text)


class OpenFile:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, traceback): # Teardown Phase
        self.file.close()
    
with OpenFile('random_rough.txt', 'r') as file:
    text2 = file.read()
    
print(text2)

from contextlib import contextmanager

@contextmanager
def open_file(file, mode):
    f = open(file, mode)
    yield f
    f.close()
    
with open_file('random_rough.txt', 'r') as file:
    text3 = file.read()
    
print(text3)