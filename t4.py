# create a directory storing student names and marks.

students = {"Manthan": 85, "Aarav": 90, "Riya": 78, "Kavya": 92, "Aditya": 88}
print(students)

# Add a new key-value pair to an existing dictionary.

students["Ananya"] = 95
students["Jay"] = 87
print(students)

# Delete a key-value pair from a dictionary.    

del students["Riya"]
print(students)

# Merge two dictionaries into one.

a = {"Manthan": 85, "Aarav": 90}
b = {"Riya": 78, "Kavya": 92}
a.update(b)
print(a)

#Check if a key exists in a dictionary.

print("Aarav" in students) 

# Count word frequency in a given string using a dictionary.

text = "Hello world! Welcome to the world of Python programming."
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print(freq)

# Find the key with the maximum value in a dictionary.

students = {"Manthan": 85, "Aarav": 90, "Riya": 78, "Kavya": 92, "Aditya": 88}
print(max(students, key=students.get))

# Reverse the keys and values in a dictionary.

d = {"Manthan": 85, "Aarav": 90, "Riya": 78, "Kavya": 92, "Aditya": 88}
reversed_d = {v: k for k, v in d.items()}
print(reversed_d)

# Update the value for a specific key.

students["Manthan"] = 95
print(students)

# Convert a list of tuples into a dictionary.

tuples = [("Manthan", 85), ("Aarav", 90), ("Riya", 78), ("Kavya", 92), ("Aditya", 88)]
print(dict(tuples))


   