# Jeremías Branger
# 4/15/26
# This file demonstrates how to read data from a text file.
# read()
# readline()
# readlines()

def ReadFileRead():
    # Declare variables
    data = ""

    # Display intro
    print("WELCOME TO THE USER INFO PROGRAM!!\n")
    print("This program will display the contents of a file\n\n")

    # open file "userdata.txt" for reading
    # r will establish a connnection to read in
    # does not actually read anything in yet
    # r means read data in from a file and always starts at the beginning
    with open("userdata.txt", "r") as infile:
        # Read method reads in an entire file at once
        data = infile.read()

    # Display data on screen
    print(data)

def ReadFileReadLine():
    # Declare variables
    name = fileName = ""
    age = 0

    # Display Intro
    print("WELCOME TO THE USER INFO PROGRAM!!\n")
    print("This program will display the contents of a file\n\n")

    # prompt user for name of file
    fileName = input("Please enter the file name to open (incl ext): ").strip()

    # open file filename for reading
    with open(fileName, "r") as infile:
        # .readline() will read only 1 line everytime it is called and always starts at the top
        # every line has built in enter
        # all data read in is stored as a file
        name = infile.readline().strip()   # bob
        age = int(infile.readline())  # next line

    # display contents to screen
    print(name, age)

    # Display age in 10 years
    print(f"In 10 years you'll be {age+10}!")


def ReadFileReadLines():
    # Declare variables
    fileName = ""
    testList = []

    # Display Intro
    print("WELCOME TO THE USER INFO PROGRAM!!\n")
    print("This program will display the contents of a file\n\n")

    # prompt user for name of file
    fileName = input("Please enter the file name to open (incl ext): ").strip()

    # open file filename for reading
    with open(fileName, "r") as infile:
        # readlines() will read 1 line at a time starting at top but thro all file
        # testList = infile.readlines()

        # print(testList)

        # can simply display each line and strip away enter
        # for line in infile.readlines()
        #    print(line.strip())

        # or to save to a list you can do this
        for line in infile.readlines():
            testList.append(line.strip())

        print(testList)

        # display contents to sreen using loop
        for item in testList:
            print(item, end=" ")

ReadFileReadLines()