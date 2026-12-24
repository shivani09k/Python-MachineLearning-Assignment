# Write a program which accepts one number and prints multiplication table of that number

def MultiplicationNumber(No):
    table = []
    for i in range(1,11,1):
       table.append(No * i)
    return table

def main():
    No = int(input("Enter the number : "))
    Table = MultiplicationNumber(No)
    print(*Table)

if __name__ == "__main__":
    main()