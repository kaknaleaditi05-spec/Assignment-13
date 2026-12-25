def AreaCircle(r):
    pi=3.14
    Area = pi*r*r
    return Area

def main():
    value = int(input("Radius of circle is:"))
    Result = AreaCircle(value)

    print("Area of Circle is:",Result)

if __name__ == "__main__":
    main()