def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_height(prompt):
    while True:
        size = get_int(prompt)
        if 1 <= size <= 8:
            return size
        else:
            print("Height must be between 1 and 8.")

def print_pyramid(height):
    for row in range(1, height + 1):
        print(" " * (height - row), end="")
        print("#" * row)

def main():
    height = get_height("Height: ")
    print_pyramid(height)

main()
