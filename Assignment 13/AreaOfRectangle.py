# Write a program which accepts length and width of rectangle and prints area

def AreaOfRectangle(Length, Width):
    Area = Length * Width
    return Area

def main():
    Length = int(input("Enter the Length : "))
    Width = int(input("Enter the Width : "))

    Result = AreaOfRectangle(Length, Width)
    print("Area of rectangale : ",Result)

if __name__ == "__main__":
    main()