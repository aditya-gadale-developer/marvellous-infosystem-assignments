Cube = lambda No:(No**3)
    

def main():
    Value = int(input("Enter the Number:"))

    Ret = Cube(Value)

    print("The cube of the number is:",Ret)

if __name__=="__main__":
    main()