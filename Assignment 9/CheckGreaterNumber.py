# write a program which contains one function CheckGreater() that accepts two numbers 
# and prints the greater number

def CheckGreater(No1, No2):
    if(No1 > No2):
        return No1
    else:
        return No2

def main():
    No1 = int(input("Enter First Number : "))
    No2 = int(input("Enter Second Number : "))
    Result = CheckGreater(No1, No2)
    print(Result,"is greater")

if __name__ == "__main__":
    main()