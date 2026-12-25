def main():
    Marks  = int(input("Enter Marks:"))

    if Marks >= 75:
        print("Distinction")
    elif Marks >= 60:
        print("First class")
    elif Marks >= 50:
        print("Second class")
    else:
        print("Fail")

if __name__ == "__main__":
    main()