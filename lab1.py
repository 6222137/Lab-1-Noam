print("Hello, world!")

def input_output():
    # getting input from the user
    name = input("Enter your name:")
    print("Hello,", name)
    age = int(input("Enter your age: "))
    height = float(input("Enter your height in meters: "))

    # outputting the collected data
    print(f"Hello, {name}!")
    print(f"You are {age} years old.")
    print(f"Your height is {height} meters.")

# Call the function
input_output()