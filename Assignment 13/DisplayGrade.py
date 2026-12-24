# Write a program ehich accepts marks and dsiplays grade

def DisplayGrade(Marks):
    if Marks < 50 and Marks > 0 :
        return "Fail"
    elif Marks >= 50 and Marks < 60 :
        return "Second Class"
    elif Marks >=60 and Marks < 75 :
        return "First Class"
    elif Marks >=75 and Marks < 100 :
        return "Distinction"
    else:
        return "Marks invalid"

def main():
    Marks = float(input("Enter marks : "))
    Result = DisplayGrade(Marks)
    print(Result)

if __name__ == "__main__":
    main()