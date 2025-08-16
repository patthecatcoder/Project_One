# Create an empty list to store names
names = []

# Input 5 names from the user
for i in range(5):
    name = input(f"Enter name {i+1}: ")
    names.append(name)

# Sort the list alphabetically
names.sort()

# Display the sorted names
print("\nNames in alphabetical order:")
for name in names:
    print(name)