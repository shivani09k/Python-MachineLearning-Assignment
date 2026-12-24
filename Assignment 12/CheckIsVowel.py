# Write a program which accepts one character and checks whether it is vowel or consonant

def CheckISVowel(Char):
  if len(Char) != 1 or not Char.isalpha():
    return "Invalid input"
  return "Vowel" if Char.lower() in "aeiou" else "Consonant"

def main():
    Char = input("Enter a one character : ")
    Result = CheckISVowel(Char)
    print(Char,"is",Result)

if __name__ == "__main__":
    main()