# Find union of two sets.

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)

#Find intersection of two sets.

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)

# Check if one set is a subset of another.

a = {1, 2, 3}
b = {1, 2, 3, 4, 5}
print(a.issubset(b))

# Convert a list with duplicate values into a set to remove duplicates.

nums = [1, 2, 2, 3, 4, 4, 5]
print(set(nums))

