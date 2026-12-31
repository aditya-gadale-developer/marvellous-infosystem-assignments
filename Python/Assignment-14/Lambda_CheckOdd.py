ChkEven = lambda No:(No % 2 != 0)
    


def main():
    Value = int(input("Enter the first number:"))

    Ans = ChkEven(Value)

    print("Result",Ans)

if __name__=="__main__":
    main()