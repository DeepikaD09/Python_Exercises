# Tuple initialization
location = (37.7749, -122.4194)

print(location)

# Immutability test
try:
    location[1] = -122.5000
except TypeError as e:
    print(e)

# Single-element syntax
single_val1 = (10)
single_val2 = (10,)

print(single_val1)
print(type(single_val1))

print(single_val2)
print(type(single_val2))


# TASK 2: Explicit Type Casting (tuple <-> list)

# Mutable list of scores
score_list = [85, 90, 78, 95, 88]

print(score_list)

# Convert list into tuple
immutable_scores = tuple(score_list)

print(immutable_scores)
print(type(immutable_scores))

# Verify tuple immutability
try:
    immutable_scores[0] = 100
except TypeError as e:
    print(e)

# Convert tuple back into list
mutable_scores = list(immutable_scores)

mutable_scores.append(100)

print(mutable_scores)


# TASK 3: Tuple Unpacking and Nested Tuple Matrix

# Tuple unpacking
latitude, longitude = location

print("Latitude:", latitude)
print("Longitude:", longitude)

# Two-dimensional nested tuple
matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

print(matrix)

# Extract values using chained indexing
print(matrix[1][1])
print(matrix[2][1])


# TASK 4: Set Fundamentals and Empty Set Rules


# Set with duplicate elements
unique_ids = {1, 2, 3, 3, "A", "B", 4}

print(unique_ids)
print(len(unique_ids))

# Empty dictionary
empty_1 = {}

print(type(empty_1))

# Empty set
empty_2 = set()

print(type(empty_2))


# TASK 5: List Deduplication and Set Methods
# Remove duplicates from list
duplicate_log = [
    "hello", "world", "hello", "python", "world"
]

clean_log = list(set(duplicate_log))

print(duplicate_log)
print(clean_log)

# Set modification methods
numbers_set = {1, 2, 3, 4}

print(numbers_set)
# Add one element
numbers_set.add(5)
print(numbers_set)
# Remove one element
numbers_set.remove(3)
print(numbers_set)
# Add multiple elements
numbers_set.update([6, 7, 8])
print(numbers_set)
# Set item assignment rejection
try:
    unique_ids[0] = 99
except TypeError as e:
    print(e)


# TASK 6: Immutable Set using frozenset()
# Create immutable set
static_set = frozenset([1, 2, 3, 3, 4, 5])

print(static_set)
print(type(static_set))

# Attempt to modify frozenset
try:
    static_set.add(5)
except AttributeError as e:
    print(e)


# TASK 7: Tuple Slicing, Reversal and Comprehension
# Define tuple
data_tuple = (1, 2, 3, 4, 5)

print(data_tuple)

# Tuple slicing
sliced_tuple = data_tuple[1:4]

print("Sliced Tuple [1:4]:", sliced_tuple)

# Reverse tuple
reversed_tuple = data_tuple[::-1]

print("Reversed Tuple:", reversed_tuple)

# Tuple comprehension with explicit casting
even_tuple = tuple(
    num for num in data_tuple if num % 2 == 0
)

print("Even Numbers Tuple:", even_tuple)

