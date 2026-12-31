def SumFactors(No):
    Total = 0
    for i in range(1, (No // 2) + 1):
        if No % i == 0:
            Total = Total + i
    return Total

def main():
    Value = int(input("Enter number: "))
    Ret = SumFactors(Value)
    print("Addition of factors is:", Ret)

if __name__ == "__main__":
    main()
