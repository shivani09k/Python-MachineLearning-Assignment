# Write a program which accepts one number and printsquare of that number 

def Square(No):
    return No * No

def main():
    No = int(input("Enter the number : "))
    Result = Square(No)
    print("Square of the number : ", Result)

if __name__ == "__main__":
    main()