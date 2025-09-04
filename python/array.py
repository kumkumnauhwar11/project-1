import array  # Import the array module

# Create an integer array
arr = array.array("i",[10, 20, 30, 40, 50])

# Printing the array
print("Array elements are:")
for i in arr:
    print(i)

# Adding an element
arr.append(60)
print("After appending:", arr)

# Removing an element
arr.remove(20)
print("After removing 20:", arr)


