'''
WRITING IN ALL CAPS IS LIKE YELLING.

Best to use your “indoor voice” sometimes, writing entirely in lowercase.

In a file called indoor.py, implement a program in Python that prompts the user for input and then outputs that same input in lowercase. Punctuation and whitespace should be outputted unchanged. You’re welcome, but not required, to prompt the user explicitly, as by passing a str of your own as an argument to input.
'''

# promt user for an input
variable = input("Please enter a string: ")

# modify the input to be lowercase
variable = variable.lower()

# print the modified input
print(variable)


# alternatives
# print(input("Please enter a value: ").lower())
