# 1. Positional Arguments
def student(name, age):
    print("Positional:", name, age)

student("Ravi", 22)
# 2. Keyword Arguments
def student_info(name, age):
    print("Keyword:", name, age)

student_info(age=22, name="Ravi")
# 3. Default Arguments
def employee(name, age=25):
    print("Default:", name, age)
employee("Kiran")
employee("Ravi", 30)
# 4. Arbitrary Positional Arguments (*args)
def total(*args):
    print("Args:", args)
    print("Total:", sum(args))
total(10, 20, 30, 40)
# 5. Arbitrary Keyword Arguments (**kwargs)
def user(**kwargs):
    print("Kwargs:", kwargs)
user(name="Ravi", age=22, city="Hyderabad")
# 6. Return Multiple Values and Unpacking
def calculate():
    return 10, 20, 30
a, b, c = calculate()
print("Unpacked values:", a, b, c)





# 1. Lambda Syntax
add = lambda a, b: a + b
print("Addition:", add(10, 20))

# 2. Inline Lambda Function
result = (lambda a, b, c: a + b + c)(1, 2, 3)
print("Inline Addition:", result)

# 3. Lambda with Default Parameter
square = lambda x=10: x ** 2
print("Default Square:", square())
print("Square of 5:", square(5))

# 4. Lambda with Multiple Arguments
multiply = lambda a, b: a * b
print("Multiplication:", multiply(5, 4))
# List of friends
friends = [
    ("Alice", 25),
    ("Bob", 22),
    ("Charlie", 30)
]
# 1. Sort by Age (Index 1)
friends.sort(key=lambda x: x[1])
print("Sorted by Age:")
print(friends)

# 2. Sort by Name Length (Index 0)
friends.sort(key=lambda person: len(person[0]))
print("Sorted by Name Length:")
print(friends)

# 3. Sort by Name Alphabetically
friends.sort(key=lambda person: person[0])
print("Sorted Alphabetically:")
print(friends)






# 1. Dictionary Packing using **kwargs
def receive_user_data(**kwargs):
    print("User Data:")
    print(kwargs)

receive_user_data(

    name="Ravi",
    age=22,
    city="Hyderabad"
)

# 2. Server Connection Function
def connect_to_server(ip, port, username, password):
    print("\nServer Connection Details")
    print("IP:", ip)
    print("Port:", port)
    print("Username:", username)
    print("Password:", password)

# 3. Server Configuration Dictionary
server_info = {
    "ip": "192.168.0.1",
    "port": 22,
    "username": "admin",
    "password": "xyz"
}

# 4. Dictionary Unpacking
connect_to_server(**server_info)









# 1. Declare Global Variable
accuracy = 0.85

print("Before Update:", accuracy)


# 2. Define Function to Update Global Variable
def update_accuracy():
    global accuracy
    accuracy = 0.90


# 3. Call Function
update_accuracy()


# 4. Print Updated Global Variable
print("After Update:", accuracy)