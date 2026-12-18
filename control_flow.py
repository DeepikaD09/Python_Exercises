
# Original dictionary
hyperparams = {
    "layers": 3,
    "units": 256,
    "dropout": 0.2
}
# Dictionary comprehension
doubled = {
    k: v * 2 for k, v in hyperparams.items()
}
print("Original Dictionary:", hyperparams)
print("Doubled Dictionary:", doubled)

# Using items()
print("Dictionary Items:", hyperparams.items())
# Boolean variables
a = True
b = False
print("True as Integer:", int(a))
print("False as Integer:", int(b))
# Boolean addition
print("Boolean Addition:", a + b)
# String truthiness
empty_string = ""
non_empty_string = "Python"
print("Empty String:", bool(empty_string))
print("Non-Empty String:", bool(non_empty_string))
a = True
b = False
print("AND:", a and b)
print("OR:", a or b)
print("NOT:", not a)











# Student marks
mark = 75
if mark >= 40:
    print("Result: Passed")

    if mark >= 90:
        print("Grade: A")
    elif mark >= 75:
        print("Grade: B")
    elif mark >= 60:
        print("Grade: C")
    else:
        print("Grade: D")
else:
    print("Result: Failed")

# Temperature reading
temperature = 18

if temperature < 0:
    print("Weather Alert: Freezing")

elif temperature <= 14:
    print("Weather Alert: Cold")

elif temperature <= 24:
    print("Weather Alert: Mild")

else:
    print("Weather Alert: Hot")









# List of tweets
tweets = [
    "Exploring AI applications",
    "Machine learning is the future",
    "Having lunch",
    "New GenAI advances"
]
print("Filtered Tweets:")
for tweet in tweets:
    if "AI" in tweet or "Machine learning" in tweet:
        print(tweet)

# Customer feedback
comments = [
    "Great service",
    "Excellent response time",
    "Had to wait",
    "Excellent support"
]
print("Direct Search:")
for comment in comments:
    if "excellent" in comment:
        print(comment)
print("\nCase-Insensitive Search:")

for comment in comments:
    if "excellent" in comment.lower():
        print(comment)





# Task 4: range() Function

# 1. Single Argument: range(stop)
print("Numbers from 0 to 4:")
for i in range(5):
    print(i, end=" ")

# 2. Two Arguments: range(start, stop)
print("\n\nNumbers from 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")

# Convert range into a list
numbers = list(range(1, 11))
print("\n\nList from 1 to 10:", numbers)

# 3. Three Arguments: range(start, stop, step)
# Even numbers
even_numbers = list(range(2, 101, 2))
print("\nEven Numbers:", even_numbers)

# Multiples of 10
multiples = list(range(10, 101, 10))
print("\nMultiples of 10:", multiples)





# Task 5: Using Underscore (_) in For Loop

# Execute the loop 5 times without using the loop variable
for _ in range(5):
    print("Analyzing data...")
