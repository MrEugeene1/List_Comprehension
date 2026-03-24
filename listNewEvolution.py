# Old way: Using a for loop to build a list
my_list = []
for i in range(10):
    if i % 2 == 0:  # Check if the number is even
        my_list.append(i)  # Add even numbers to the list
print(my_list)  # Output: [0, 2, 4, 6, 8]

# New way: Using list comprehension (more concise and Pythonic)
# Achieves the same result in a single line
my_list = [i for i in range(10) if i % 2 == 0]
print(my_list)  # Output: [0, 2, 4, 6, 8]