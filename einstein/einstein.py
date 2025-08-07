'''
Einstein
Even if you haven’t studied physics (recently or ever!), you might have heard that , wherein represents energy (measured in Joules), represents mass (measured in kilograms), and

represents the speed of light (measured approximately as 300000000 meters per second), per Albert Einstein et al. Essentially, the formula means that mass and energy are equivalent.

In a file called einstein.py, implement a program in Python that prompts the user for mass as an integer (in kilograms) and then outputs the equivalent number of Joules as an integer. Assume that the user will input an integer.
'''

# prompt user for mass input
mass = input("Please enter mass in kilograms: ")

# speed of light constant
speed_of_light = 300000000  # in meters per second

# calculate energy using E = mc^2
energy = int(mass * (speed_of_light ** 2))

# output the equivalent energy in Joules
print(f"The equivalent energy is {energy} Joules.")

# alternatives
print(f"The equivalent energy is {int(mass * (300000000 ** 2))} Joules.")
print(f"The equivalent energy is {int(mass * 90000000000000000)} Joules.")
