# 1. LAMBDA FUNCTIONS

# Lambda with two arguments
add = lambda a, b: a + b
print("Addition:", add(10, 20))

# Lambda for square
square = lambda x: x ** 2
print("Square:", square(5))

# Inline lambda invocation
result = (lambda a, b, c: a + b + c)(1, 2, 3)
print("Inline Addition:", result)

# 2. DICTIONARY PACKING (**kwargs)
def receive_user_data(**kwargs):
    print("\nUser Data:", kwargs)
receive_user_data(name="Ravi", age=22, city="Vizag")

# 3. DICTIONARY UNPACKING (**dictionary)

def student(name, age, city):
    print("\nStudent Details:")
    print("Name:", name)
    print("Age:", age)
    print("City:", city)
student_info = {
    "name": "Ravi",
    "age": 22,
    "city": "Vizag"
}
student(**student_info)

# 4. GLOBAL AND LOCAL SCOPE
accuracy = 0.85
def update_accuracy():
    global accuracy
    accuracy = 0.90
update_accuracy()
print("\nUpdated Global Accuracy:", accuracy)
def calculate():
    score = 100
    print("Local Score:", score)
calculate()












import os

# 1. CREATE / WRITE
file = open("student.txt", "w")

file.write("Welcome to Python\n")
file.write("Learning File Handling")

file.close()

print("File Created Successfully")


# 2. READ
file = open("student.txt", "r")

print("\nOriginal File Content:")
print(file.read())

file.close()


# 3. UPDATE / APPEND
file = open("student.txt", "a")

file.write("\nLearning Python Programming")

file.close()

print("Content Appended Successfully")


# 4. READ UPDATED CONTENT
file = open("student.txt", "r")

print("\nUpdated File Content:")
print(file.read())

file.close()


# 5. OVERWRITE EXISTING CONTENT
file = open("student.txt", "w")

file.write("New Python Content")

file.close()

print("\nAfter Overwriting:")

file = open("student.txt", "r")
print(file.read())
file.close()


# 6. DELETE FILE
os.remove("student.txt")

print("\nFile Deleted Successfully")






# 1. TEXT FILE

with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python\n")
    file.write("File Handling")

print("Text File Created")


# Read text file
with open("sample.txt", "r", encoding="utf-8") as file:
    print("\nText File Content:")
    print(file.read())


# 2. BINARY FILE

# Create binary file
with open("sample.bin", "wb") as file:
    file.write(bytes([10, 20, 30, 40, 50]))

print("\nBinary File Created")


# Read binary file
with open("sample.bin", "rb") as file:
    data = file.read()
    print("Binary Data:", data)


# 3. ABSOLUTE PATH

import os

absolute_path = os.path.abspath("sample.txt")

print("\nAbsolute Path:")
print(absolute_path)


# 4. RELATIVE PATH

relative_path = "./sample.txt"

print("\nRelative Path:")
print(relative_path)

# Read using relative path
with open(relative_path, "r", encoding="utf-8") as file:
    print("\nRelative Path File Content:")
    print(file.read())














# 1. CREATE SAMPLE FILE

with open("sample.txt", "w") as file:
    file.write("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    file.write("0123456789")
    file.write("HELLO PYTHON FILE HANDLING")

# 2. OPEN FILE IN READ MODE
file = open("sample.txt", "r")

# 3. READ FIRST 8 CHARACTERS
data = file.read(8)
print(data)

# 4. CHECK CURRENT CURSOR POSITION
position = file.tell()
print(position)


# 5. MOVE CURSOR TO POSITION 20
file.seek(20)
print(file.tell())

# 6. READ REMAINING CONTENT
remaining = file.read()
print(remaining)

# 7. CLOSE FILE
file.close()
print(file.closed)


















# 1. MANUAL FILE CLOSURE

file = open("sample.txt", "w")

file.write("Hello Python File Handling")

print(file.closed)

# Manually close file
file.close()

print(file.closed)


# 2. CONTEXT MANAGER

with open("sample.txt", "r") as file:

    content = file.read()

    print(content)

    print(file.closed)


# Check file status outside the block
print(file.closed)











# 1. CREATE FILE WITH MULTIPLE LINES
with open("students.txt", "w") as file:
    file.write("Ravi\n")
    file.write("Kiran\n")
    file.write("Arun\n")
    file.write("Rahul\n")

# 2. READ FILE AND CONVERT INTO LIST
with open("students.txt", "r") as file:
    lines = file.read().splitlines()
print(lines)

# 3. ACCESS LINES USING INDEX
print(lines[0])
print(lines[1])
print(lines[2])

# 4. WRITE MODE - OVERWRITE CONTENT
with open("students.txt", "w") as file:
    file.write("New Student 1\n")
    file.write("New Student 2\n")
print("\nAfter Write Mode:")
with open("students.txt", "r") as file:
    print(file.read())

# 5. APPEND MODE - ADD NEW CONTENT
with open("students.txt", "a") as file:
    file.write("New Student 3\n")
    file.write("New Student 4\n")
print("After Append Mode:")
with open("students.txt", "r") as file:
    print(file.read())










import csv

# 1. CREATE CSV FILE

with open("usage.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Date", "User", "Model", "Tokens"])

    writer.writerow(["2026-11-01", "Ravi", "GPT", 1200])
    writer.writerow(["2026-11-02", "Kiran", "GPT", 2500])
    writer.writerow(["2026-11-03", "Arun", "GPT", 1800])
    writer.writerow(["2026-11-04", "Rahul", "GPT", 3500])


print("CSV File Created Successfully")


# 2. READ CSV FILE

with open("usage.csv", "r") as file:

    csv_reader = csv.reader(file)


    # 3. SKIP HEADER USING next()

    header = next(csv_reader)

    print("\nCSV Header:", header)


    # 4. CREATE DICTIONARY USING COMPREHENSION

    daywise_tokens = {
        row[0]: int(row[3])
        for row in csv_reader
    }

    print("\nDaywise Token Usage:")
    print(daywise_tokens)


    # 5. FIND MAXIMUM TOKEN USAGE

    max_date = max(
        daywise_tokens,
        key=daywise_tokens.get
    )

    print("\nMaximum Token Usage Date:", max_date)

    print("Maximum Tokens:", daywise_tokens[max_date])