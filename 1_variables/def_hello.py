# This file is part of the Python Hello World project.
# It defines a simple function to greet the user.
def hello(to="world"):
    print(f"Hello, {to}!")


hello()
name = input("What's your name?\n")
hello(name)
