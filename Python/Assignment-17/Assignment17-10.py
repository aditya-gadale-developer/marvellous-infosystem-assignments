def SumDigits(No):
    Total = 0
    while No > 0:
        Digit = No % 10
        Total = Total + Digit
        No = No // 10
    return Total

def main():
    Value = int(input("Enter number: "))
    Ret = SumDigits(Value)
    print("Addition of digits:", Ret)

if __name__ == "__main__":
    main()
