# Ask user for their name
name = input("What's your name? \n")

# remove whitespace from the name and capitalize the first letter of each word
name = name.strip().title()

# Say hello to user
print(f"Hello, {name}")
# print("Hello, ", name)

# print("Hello, ", end="")
# print(name)

# print("Hello, " + name)
