# Write a program which accepts one number and print Cube of that number 

def CubeNumber(No):
    return No ** 3  # Which is equivalent to no * no * no

def main():
    No = int(input("Enter the number : "))
    Result = CubeNumber(No)
    print("Cube of the number : ", Result)

if __name__ == "__main__":
    main()