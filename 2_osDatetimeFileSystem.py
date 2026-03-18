import os

# print(help(os))
# print(dir(os))

print(os.getcwd()) # get current working directory

# os.chdir(path) # for change working directory 

print(os.listdir()) # contents in the directory

# os.mkdir or os.makedirs()  For creating directories
# os.rmdir or os.removedirs() For removing directories -- removedirs -- multiple subdirectories too same goes for makedirs

# print(os.stat('1_intro.py')) for details of the file
# to print directory tree and print all the files withing -- os.walk()
for dirpath, dirnames, filenames in os.walk(os.getcwd()):
    print('Current Path: ', dirpath)
    print('Directories: ', dirnames)
    print('Files: ', filenames)
    
print(os.path.isdir('C:/Users/saipu/OneDrive/Desktop/python-rough')) # backward slashes should be in forward slashes for correct parsing of the path

print(dir(os.path))

import datetime

d = datetime.date(2022, 8, 29)
print(d, type(d))
today_date = datetime.date.today()
print(today_date)
print(today_date.weekday(), today_date.isoweekday())
# Normal weekday -- monday 0 sunday 6, isoweekday -- monday 1 sunday 7

print((today_date - d))

time_now = datetime.datetime.now()
print(time_now)

dt_today = datetime.datetime.today()
dt_now = datetime.datetime.now()
dt_utcnow = datetime.datetime.now(datetime.UTC) # utcnowis deprecated


with open('random_rough.txt', 'r') as file: # context manager
    text_from_file =  file.readline()
    print(text_from_file, len(text_from_file)) # readline reads only line wise whereas reads every line
    # at once
with open('random_rough.txt', 'a') as file:
    for i in range(1, 100):
        file.write(f'This is line number {i}\n')
    
