import re

text_to_search = r'''
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
01234567890

Ha Haa
Meta Characters (Need to be escaped):
. ^ $ * + ? { } [ ] \ | ( )

coreyms.com

321-555-4321
123.555.1234
123 456 7890

Mr. Schafer
Mr Smith
Ms Davis
Mrs. Robinson
Mr. T
'''

sentence = 'Start a sentence and then bring it to an end'

# Raw strings -- prefixed with r'', tells python to not handle backslashes or any in string operations like in fstrings

pattern = re.compile(r'abc')

matches = pattern.finditer(text_to_search)
for index, match in enumerate(matches):
    print(f"{index} -- {match.span()}")
    
'''
. - Any character except newline
\d - any digit 0 - 9
\D - Not a digit
\w - word character (a-z, A-Z, 0-9)
\W - not a word character
\s - whitespace - tab, newline, space
\S - not a whitespace
\b - word boundary
\B - not a word boundary
^ - beginning of a string
$ - end of a string
[] - matches chars in brackets
[^ ] - matches chars not in brackets

Quantifiers
* - 0 or more
+ - 1 or more
? - 0 or 1
{3} - exact number
{3, 4} = range(minimum, maximum)

| - either or
( ) - group

'''

phone_and_ip_pattern = re.compile(r'\d\d\d[.\s-]\d\d\d[.\s-]\d\d\d')
phone_matches = phone_and_ip_pattern.finditer(text_to_search)
for match in phone_matches:
    print(match)
    
honorifics_pattern = re.compile(r'M(r|s|rs)\.?\s[A-Z]\w*')
all_honorifics_matched = honorifics_pattern.finditer(text_to_search)
for match in all_honorifics_matched:
    print(match)
    
urls = '''
https://www.google.com
http://coreyms.com
https://youtube.com
https://www.nasa.gov
'''

urls_pattern = re.compile(r'https?://(www\.)?\w+\.(com|edu|gov|in)')
all_urls_matched = urls_pattern.finditer(urls)
for match in all_urls_matched:
    print(match)
    
try:
    file = open('random_file.txt')
except FileNotFoundError:
    print("File does not exist")
except Exception:
    print("Hit an unknown exception")
else: # else runs when try works without hitting an except
    print(file.read())
    file.close()  
finally: # runs always
    print("End of program")