
# ==========================================
# TASK 1: THREE PILLARS OF FUNCTION DESIGN
# ==========================================

# Three pillars:
# 1. Task/Goal: What the function does.
# 2. Input: Data passed through parameters.
# 3. Output: Result returned by the function.

# Built-in function examples

print("Hello Python")       # Displays output on terminal
print(100)                  # Displays an integer

numbers = [10, 20, 30, 40]
print("Length:", len(numbers))  # Returns 4


# ==========================================
# TASK 2: POSITIONAL ARGUMENTS
# ==========================================

def display_weather(temperature, humidity, wind_speed):
    print("Temperature:", temperature)
    print("Humidity:", humidity)
    print("Wind Speed:", wind_speed)


print("\n--- TASK 2: POSITIONAL ARGUMENTS ---")

# Missing arguments demonstration
try:
    display_weather()
except TypeError as e:
    print("Error:", e)

# Valid positional arguments
display_weather(22, 70, 30)


# ==========================================
# TASK 3: KEYWORD ARGUMENTS
# ==========================================

print("\n--- TASK 3: KEYWORD ARGUMENTS ---")

# Keyword arguments (order does not matter)
display_weather(humidity=80, wind_speed=40, temperature=30)

# Unexpected keyword demonstration
try:
    display_weather(temperature=30, humidity1=80, wind_speed=40)
except TypeError as e:
    print("Error:", e)

# Positional arguments followed by keyword arguments
display_weather(10, wind_speed=20, humidity=60)

# Invalid: positional argument after keyword argument
# This produces a SyntaxError, so it is demonstrated
# using compile() to prevent the entire program from stopping.

try:
    compile(
        "display_weather(wind_speed=20, 10, 60)",
        "<example>",
        "exec"
    )
except SyntaxError as e:
    print("Error: Positional argument follows keyword argument")


# ==========================================
# TASK 4: DEFAULT ARGUMENTS
# ==========================================

def adjust_lighting(room, brightness=75, color_temperature=4000):
    print("Room:", room)
    print("Brightness:", brightness)
    print("Color Temperature:", color_temperature)


print("\n--- TASK 4: DEFAULT ARGUMENTS ---")

# Using default values
adjust_lighting("Living Room")

# Overriding one default value
adjust_lighting("Kitchen", brightness=50)


# ==========================================
# TASK 5: ARBITRARY POSITIONAL ARGUMENTS
# ==========================================

def calculate_total_cost(base_cost, *items):
    print("Base Cost:", base_cost)
    print("Items:", items)
    print("Data Type:", type(items))

    total = base_cost + sum(items)
    print("Total Cost:", total)


print("\n--- TASK 5: *args ---")

# No additional positional arguments
calculate_total_cost(5)

# Multiple additional positional arguments
calculate_total_cost(5, 10, 15, 20, 25)


# ==========================================
# TASK 6: ARBITRARY KEYWORD ARGUMENTS
# ==========================================

def display_user_info(**user_data):
    print("User Information:", user_data)
    print("Data Type:", type(user_data))


print("\n--- TASK 6: **kwargs ---")

# Zero keyword arguments
display_user_info()

# Two keyword arguments
display_user_info(name="Alice", age=30)

# Three keyword arguments
display_user_info(name="Bob", age=25, membership="Premium")


# ==========================================
# TASK 7: RETURN STATEMENTS
# ==========================================

def add(a, b):
    return a + b
print("\n--- TASK 7: RETURN STATEMENT ---")

result = add(10, 20)
print("Addition Result:", result)

# Multiple values returned as a tuple
def get_metrics(base_val=10):
    return base_val, base_val * 10, base_val * 100, base_val * 1000

print("\n--- MULTIPLE RETURN VALUES ---")

# Receiving the returned tuple
metrics = get_metrics(10)
print("Returned Tuple:", metrics)
print("Data Type:", type(metrics))

# Unpacking tuple into four variables
w, x, y, z = get_metrics(10)

print("w =", w)
print("x =", x)
print("y =", y)
print("z =", z)
