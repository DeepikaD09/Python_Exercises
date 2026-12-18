
# Experiment 1: Standard concatenation (+)

list1 = [1, 2, 3]

print("Original list1:", list1)
print("Original memory address:", id(list1))

# Standard concatenation
list1 = list1 + [4, 5, 6]

print("\nAfter using +:")
print("Updated list1:", list1)
print("Updated memory address:", id(list1))


# Experiment 2: Augmented assignment (+=)

list2 = [1, 2, 3]

print("\nOriginal list2:", list2)
print("Original memory address:", id(list2))

# Augmented assignment
list2 += [4, 5, 6]

print("\nAfter using +=:")
print("Updated list2:", list2)
print("Updated memory address:", id(list2))

















# 1. For Loop Iteration

ip_list = ["10.0.0.1", "10.0.0.2", "10.0.0.3"]

print("List of IP Addresses:")

for ip in ip_list:
    print(ip)


# 2. Membership Checking

target_ips = ["10.0.0.2", "10.0.0.5"]

print("\nMembership Search Results:")

for ip in target_ips:
    if ip in ip_list:
        print(ip, "exists in the IP list")
    else:
        print(ip, "does not exist in the IP list")

        # 1. Direct Assignment (Shared Memory Reference)

        list_a = [10, 20, 30]

        list_b = list_a

        print("Before modification:")
        print("list_a:", list_a)
        print("list_b:", list_b)

        print("ID of list_a:", id(list_a))
        print("ID of list_b:", id(list_b))

        # Append an element to list_b
        list_b.append(40)

        print("\nAfter modifying list_b:")
        print("list_a:", list_a)
        print("list_b:", list_b)

        print("ID of list_a:", id(list_a))
        print("ID of list_b:", id(list_b))

        # 2. Shallow Copying (.copy())

        list_c = list_a.copy()

        print("\nBefore modifying list_c:")
        print("list_a:", list_a)
        print("list_c:", list_c)

        print("ID of list_a:", id(list_a))
        print("ID of list_c:", id(list_c))

        # Append an element to list_c
        list_c.append(50)

        print("\nAfter modifying list_c:")
        print("list_a:", list_a)
        print("list_c:", list_c)

        print("ID of list_a:", id(list_a))
        print("ID of list_c:", id(list_c))




# 1. Numerical Filtering

numbers = [2, 5, 7, 10, 14, 17, 21, 25, 28, 30]

# Filter numbers greater than 5
greater_than_5 = [num for num in numbers if num > 5]

# Filter numbers divisible by 7
divisible_by_7 = [num for num in numbers if num % 7 == 0]

print("Original numbers:", numbers)
print("Numbers greater than 5:", greater_than_5)
print("Numbers divisible by 7:", divisible_by_7)
contributors = ["alice", "BOB", "charlie", "DAVID"]
# Capitalize contributor names
capitalized_names = [name.capitalize() for name in contributors]

# Convert contributor names to lowercase
lowercase_names = [name.lower() for name in contributors]

print("\nOriginal contributors:", contributors)
print("Capitalized names:", capitalized_names)
print("Lowercase names:", lowercase_names)
# 3. Dataset Intersection

ai_team = ["Alice", "Bob", "Charlie", "David"]
data_team = ["Bob", "David", "Emma", "Frank"]

# Find common members between both teams
common_members = [name for name in ai_team if name in data_team]

print("\nAI Team:", ai_team)
print("Data Team:", data_team)
print("Common team members:", common_members)




# ==========================================
# COMPLETE INTEGRATED PYTHON PROGRAM
# File: list_comprehension_pipeline.py
# ==========================================


# TASK 1: List Concatenation vs. Augmented Assignment

print("========== TASK 1 ==========")

# Standard concatenation (+)
list1 = [2, 3]

print("List1 Initial ID:", id(list1))

list1 = list1 + [4, 5]  # Creates a NEW list

print("List1 Post-'+' ID:", id(list1))
print("List1:", list1)

# Augmented assignment (+=)
list2 = [2, 3]

print("\nList2 Initial ID:", id(list2))

list2 += [4, 5]  # Modifies the list IN-PLACE

print("List2 Post-'+=' ID:", id(list2))
print("List2:", list2)


# TASK 2: For Loop Iteration & Membership Search

print("\n========== TASK 2 ==========")

ip_list = [
    "10.0.0.1",
    "10.0.0.2",
    "10.0.0.3",
    "10.0.0.4"
]

target_ips = ["10.0.0.2", "10.0.0.5"]

print("\n--- IP Address Iteration ---")

for ip in ip_list:
    print(ip)

print("\n--- Membership Search Results ---")

for ip in target_ips:
    if ip in ip_list:
        print(f"IP {ip} found in network list.")
    else:
        print(f"IP {ip} NOT found in network list.")


# TASK 3: Shared References vs. Shallow Copying

print("\n========== TASK 3 ==========")

# Direct assignment (Shared reference)
list_a = [1, 2, 6]

list_b = list_a

list_b.append(4)

print("\n--- Shared Reference Assignment ---")

print("List A:", list_a, "| ID:", id(list_a))
print("List B:", list_b, "| ID:", id(list_b))

# Shallow copying
list_c = list_a.copy()

list_c.append(99)

print("\n--- Shallow Copy (.copy()) ---")

print("List A:", list_a, "| ID:", id(list_a))
print("List C:", list_c, "| ID:", id(list_c))


# TASK 4: List Comprehensions

print("\n========== TASK 4 ==========")

# Numerical filtering
numbers = list(range(1, 12))

# Select numbers divisible by 7
div_by_7 = [
    num for num in numbers if num % 7 == 0
]

print("\n--- List Comprehension Results ---")
print("Original Numbers:", numbers)
print("Numbers Divisible by 7:", div_by_7)

# String normalization
contributors = ["alice", "BOB", "charlie"]

capitalized = [
    name.capitalize() for name in contributors
]

print("Capitalized Contributors:", capitalized)

# Common elements across two lists
ai_team = ["Alice", "Bob", "Charlie", "David"]

data_team = ["Alice", "Charlie", "Eve", "Frank"]

common_members = [
    name for name in ai_team if name in data_team
]

print("Common Team Members:", common_members)


# ==========================================
# END OF INTEGRATED PROGRAM
# ==========================================

