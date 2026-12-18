# Define a list
numbers = [10, 20, 30, 40, 50, 60]

# 1. Extract elements from index 1 to index 3
print("numbers[1:4]:", numbers[1:4])

# 2. Extract the first three elements
print("numbers[:3]:", numbers[:3])

# 3. Extract elements from index 2 to the end
print("numbers[2:]:", numbers[2:])

# 4. Extract alternating elements
print("numbers[::2]:", numbers[::2])

# 5. Reverse the list
print("numbers[::-1]:", numbers[::-1])









# Task 1: Reverse a list using reverse()
sequence = [10, 20, 30, 40, 50]

sequence.reverse()
print("Reversed List:", sequence)


# Task 2: Sort a list in ascending order
unordered_list = [40, 10, 50, 20, 30]

unordered_list.sort()
print("Ascending Order:", unordered_list)


# Task 3: Sort a list in descending order
unordered_list.sort(reverse=True)
print("Descending Order:", unordered_list)


# Task 4: Understand the return value of sort()
numbers = [50, 20, 40, 10, 30]

print("Sort Return Value:", numbers.sort())
print("Sorted Numbers:", numbers)

