def Binary(num):
    Result = ""

    while num > 0:
        digit = num %2
        Result = str(digit) + Result
        num = num//2
    return Result
def main():
    value = int(input("Enter a Number:"))

    ans = Binary(value)
    print("Binary equivalent is :",ans)


if __name__ == "__main__":
    main()