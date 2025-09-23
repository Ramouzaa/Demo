# Function to check if number is even or odd
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Function to check if number is positive, negative
def check_sign(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"

# Function to find square
def find_square(num):
    return num ** 2

# Function to find cube
def find_cube(num):
    return num ** 3

# Main program
def main():
    # 1) Take input from user
    number = int(input("Enter a number: "))

    # 2) Check even/odd
    even_odd = check_even_odd(number)

    # 3) Check positive/negative
    sign = check_sign(number)

    # 4) Find square
    square = find_square(number)

    # 5) Find cube
    cube = find_cube(number)

    # 6) Print results
    print("\nResults:")
    print("Number:", number)
    print("Even/Odd:", even_odd)
    print("Sign:", sign)
    print("Square:", square)
    print("Cube:", cube)

# Run the program
main()
