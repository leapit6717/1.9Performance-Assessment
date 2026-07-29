print("leapit6717")

# Ask the user for input
name = input("Please enter your name: ")
studentID = input("Please enter your student ID: ")

number1 = int(input("Please enter a whole number: "))
number2 = int(input("Please enter a different second whole number: "))

# Perform calculations
multiply = number1 * number2
divide = number1 / number2
add = number1 + number2

# Display results
print(f"The result of {number1} times {number2} is: {multiply:.2f}")
print(f"The result of {number1} divided by {number2} is: {divide:.2f}")
print(f"The result of {number1} plus {number2} is: {add:.2f}")

# Compare the two numbers
if number1 > number2:
    print("Number 1 is larger than Number 2")
elif number2 > number1:
    print("Number 2 is larger than Number 1")
else:
    print("Both numbers are equal")

# Print the user's information again
print(name)
print(studentID)
