# Write a program which accepts one number and checks whether it is prime or not 

def CheckIsPrime(No):
    if No <= 1:
        return False
    
    for i in range(2, int(No ** 0.5) + 1):
        if(No % i == 0):
            return False
    return True

def main():
    No = int(input("Enter one number : "))
    Result = CheckIsPrime(No)
    if(Result):
        print(No,"is prime number")
    else:
        print(No,"is not prime number")

if __name__ == "__main__":
    main()