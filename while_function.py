
# Task 1: While Loop and Temperature Monitoring

# 1. Initialization
temperature = 70

# 2. Condition
while temperature < 80:

    # Display current temperature
    print("Current Temperature:", temperature)

    # 3. Increment
    temperature += 2

print("Temperature monitoring completed.")





# Task 2: Infinite Loop Demonstration

count = 1

try:
    while True:
        print("Server is running.S..", count)
        count += 1

        # Stop the loop after 5 iterations
        if count > 5:
            print("Stopping loop safely.")
            break

except KeyboardInterrupt:
    print("Loop interrupted by user.")

    # Task 3: Loop Control Statements

    # 1. continue Statement
    sentence = "Python is the language of the future"

    words = sentence.split()

    print("Filtered Words:")

    for word in words:
        if word.lower() in ["is", "the", "of"]:
            continue

        print(word)

    # 2. break Statement
    print("\nUser Input Validation:")

    while True:
        user_input = input("Enter at least 5 characters: ")

        if len(user_input) < 5:
            print("Error! Enter minimum 5 characters.")
            continue

        print("Input is valid. Processing...")
        break

    # 3. pass Statement
    print("\nPass Statement Example:")



    for i in range(3):
        pass

    print("Pass statement executed successfully.")



# Task 4: Nested Loops and Break Statement

for i in range(3):

    print("Outer Loop:", i)

    for j in range(3):

        if j == 1:
            break

        print("Inner Loop:", j)

print("Program Completed.")



# Task 5: While-Else Statement

print("1. Successful Loop Completion:")

count = 1

while count <= 5:
    print("Count:", count)
    count += 1

else:
    print("Loop completed successfully.")


print("\n2. Interrupted Loop using break:")

count = 1

while count <= 5:
    print("Count:", count)

    if count == 3:
        print("Loop interrupted!")
        break

    count += 1

else:
    print("Loop completed successfully.")



# Task 6: Function Definition and Invocation

# Function Definition
def greet_user():
    print("Hello! Welcome to Python Programming.")
    print("Functions make code reusable.")
    print("Thank you for learning Python.")

print("Function defined successfully.")

# Function Invocation
print("\nCalling the Function:")

greet_user()



# Task 7: Function Docstring and Help()

def calculate_square(number):
    """
    Calculate the square of a given number.

    Parameters:
        number: An integer or numeric value.

    Returns:
        The square of the given number.
    """
    return number * number


# Calling the function
result = calculate_square(5)

print("Square:", result)

# Displaying function documentation
print("\nFunction Documentation:")

help(calculate_square)







