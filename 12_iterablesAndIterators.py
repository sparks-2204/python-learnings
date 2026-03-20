# Iterables -- on a higher level, it is something that can be looped over
# For something to be iterable, it needs to have a __iter__ method 

# An iterator is an object with a state so it remembers where it is during iteration
# they get their next value using __next__ method

nums = [1, 2, 3, 4, 5]

i_nums = nums.__iter__() # also iter(nums)
# print(i_nums)
# print(next(i_nums))
# print(next(i_nums))
# print(next(i_nums))
# print(next(i_nums))
# print(next(i_nums)) # hits stop iteration error after this
# print(i_nums)

while True:
    try:
        item = next(i_nums)
        print(item)
    except StopIteration:
        break
    
class MyRange:
    def __init__(self, start, end):
        self.value = start
        self.end = end
        
    def __iter__(self):
        return self # returns an iterator
    
    def __next__(self):
        if self.value >= self.end:
            raise StopIteration
        current = self.value
        self.value += 1
        return current
    
nums = MyRange(10, 20)
print(dir(nums))
for num in nums:
    print(num)
    
def my_range(start, end):
    current = start
    while current < end:
        yield current
        current += 1
        
class Sentence:
    def __init__(self, sentence):
        self.sentence = sentence
        self.index = 0
        self.words = sentence.split(" ")
        
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.words):
            raise StopIteration
        index = self.index
        self.index += 1
        return self.words[index]
        
my_sentence = Sentence("This is a long loooooong sentence")
for word in my_sentence:
    print(word)
