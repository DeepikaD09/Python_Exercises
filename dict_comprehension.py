
# Set of uncleaned contributor names
names = {"alice", "BOB", "charlie", "DAVID"}

print("Original Names:", names)

# Using Set Comprehension
clean_names = {name.capitalize() for name in names}

print("Normalized Names:", clean_names)

# Using Traditional For Loop
loop_names = set()

for name in names:
    loop_names.add(name.capitalize())

print("Using For Loop:", loop_names)





# Original hyperparameter dictionary
hyperparams = {
    "layers": 3,
    "units": 256,
    "dropout": 0.2
}

print("Original Dictionary:", hyperparams)

# Doubling all dictionary values
doubled = {
    k: v * 2 for k, v in hyperparams.items()
}

print("Doubled Values:", doubled)

# Uppercase keys and filter values greater than 0.2
filtered = {
    k.upper(): v
    for k, v in hyperparams.items()
    if v > 0.2
}

print("Filtered Dictionary:", filtered)











# Two parallel lists
years = [2022, 2023, 2024, 2025]

dataset_sizes = [500, 750, 1000, 1500]

# Combining lists using zip() and dict()
dataset = dict(zip(years, dataset_sizes))

print("Years:", years)
print("Dataset Sizes:", dataset_sizes)

print("Combined Dictionary:", dataset)






# Yearly sales revenue
sales = {
    2022: 50000,
    2023: 80000,
    2024: 120000
}

print("Sales Revenue:", sales)

# Calculate 15% profit margin
profits = {
    year: revenue * 0.15
    for year, revenue in sales.items()
}

print("Yearly Profits:", profits)




# Boolean variables
cardio_completed = True
strength_completed = False

print("Cardio Completed:", cardio_completed)
print("Strength Completed:", strength_completed)

# Boolean addition
bonus_points = cardio_completed + strength_completed

print("Bonus Points:", bonus_points)

# Checking the data type
print("Data Type:", type(bonus_points))

# Conditional statement
if bonus_points > 0:
    print("Bonus points awarded!")
else:
    print("No bonus points awarded.")

    # 1. String Truthiness
    empty_string = ""
    non_empty_string = "Python"

    if empty_string:
        print("Empty string is True")
    else:
        print("Empty string is False")

    if non_empty_string:
        print("Non-empty string is True")
    else:
        print("Non-empty string is False")


    # 2. AND Short-Circuiting
    def check_second():
        print("Second condition evaluated")
        return True


    print("\nAND Operator:")

    if False and check_second():
        print("AND condition is True")
    else:
        print("AND condition is False")

    # 3. OR Evaluation
    print("\nOR Operator:")

    if False or check_second():
        print("OR condition is True")
    else:
        print("OR condition is False")

    # 4. NOT Operator
    print("\nNOT Operator:")

    age = 16
    has_consent = False

    result = not (age >= 18 or has_consent)

    print("Result:", result)

    if result:
        print("Age requirement not satisfied and no consent.")
    else:
        print("Age requirement satisfied or consent provided.")




