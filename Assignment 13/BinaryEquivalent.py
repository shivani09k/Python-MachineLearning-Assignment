# Write a program which accepts one number and print binary equivalent

def ToBinary(No):
    if No == 0:
        return "0"

    sign = "-" if No < 0 else ""
    num = abs(No)
    bits = []

    while num > 0:
        bits.append(str(num % 2))
        num //= 2

    return sign + "".join(reversed(bits))


def main():
    No = int(input("Enter a number : "))
    binary = ToBinary(No)
    print(No, "in binary is", binary)


if __name__ == "__main__":
    main()

