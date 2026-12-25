def perfectNumber(num):
    sum = 0
    for i in range(1,num):
        if num%i==0:
            sum = sum+i
    if sum == num:
        print("perfect Number ")
    else:
        print("Not  a perfect Number")

def main():
    value = int(input("Enter a Number:"))
    perfectNumber(value)

if __name__ == "__main__":
    main()