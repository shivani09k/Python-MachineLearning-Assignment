# Write a number which accepts one number and print its factors
def Factors(No):
    Data =[]
    for i in range (1,No+1,1):
        if(No % i == 0):
            Data.append(i)
    return Data

def main():
    No = int(input("Enter a number : "))
    Result = Factors(No)
    print("Factors are : ", *Result)

if __name__ == "__main__":
    main()