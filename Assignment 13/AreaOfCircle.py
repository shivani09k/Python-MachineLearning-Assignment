# Write a program which accepts radius of circle and print area of circle

def AreaOfCircle(Radius, PI):
    Area = Radius * Radius * PI
    return Area

def main():
    Radius = int(input("Enter the radius : "))
    Result = AreaOfCircle(Radius, PI = 3.14)
    print("Area of circle is : ",Result)

if __name__ == "__main__":
    main()