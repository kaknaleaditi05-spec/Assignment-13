def Area(l,b):
    Result = l*b
    return Result


def main():
    value1 = int(input("Enter length:"))
    value2 = int(input("Enter width:"))
    Ans = Area(value1,value2)

    print("Area of Rectangle:",Ans)

if __name__ == "__main__":
    main()