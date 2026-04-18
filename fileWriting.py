# Jeremías Branger
# 4/15/26
# This program demonstrates how to write data out to a text file.

def main():
    name = ""
    age = 0

    # Prompt for name and age
    name = input("Please enter your name: ")
    age = int(input("Please enter your age: "))

    # display to the screen
    print(f"Name: {name}")
    print(f"Age: {age}")

    # Write the name and age out to a text file
    # Open file to be able to write info to it
    # We will use the open function
    # The open function takes 2 args, the name of the file, and the mode
    # w - writing mode
    # w - if the file exists already it overwrite the file
    # w - If the file does not exist it will create it
    # This is the older style that requires no identing, but you myst close the file when done
    # outfile = open("userdata.txt", "w")

    # The newest style is the with statement
    with open("userdata.txt", "w") as outfile:
        # Syntax is object dot method
        # no built in enter in .write() method
        # The write method takes only 1 arg
        outfile.write(f"{name}\n")
        outfile.write(f"{age}")

    # This version uses the print statement to write out to a file
    # adding file = object will override going to the screen
    with open("userdata2.txt", "w") as outfile2:
        print(f"Name: {name}", file = outfile2)
        print(f"Age: {age}", file = outfile2)

    # Display outro
    print("Bye")


main()