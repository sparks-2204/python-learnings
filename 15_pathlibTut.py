from pathlib import Path

print(Path.cwd())

for file in Path().iterdir():
    print(file)
    
my_dir = Path("Directory_1")
my_file = Path("file1.txt")

print(my_dir, my_file)
print(my_file.suffix)
print(my_dir.stem, my_file.stem)

new_file_path = my_dir / "new_file.txt" # my_dir.joinpath("new_file.txt")
print(new_file_path.exists())

current_directory = Path.cwd()
print(current_directory.exists())
print(current_directory.parent.exists())
print(current_directory.parent.parent.exists())

# parent_directory = Path("..").resolve()
parent_directory = Path(__file__).resolve()
print(parent_directory)
print(Path.home())

logger_file = Path.cwd() / "wrapper.log"
print(logger_file)
print(logger_file.exists())

print(type(logger_file))

with logger_file.open() as file:
    print(file.read())