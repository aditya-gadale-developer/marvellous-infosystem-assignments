Min = lambda A,B: A if A < B else B

def main():
    No1 =int(input("Enter the first number:"))
    No2 =int(input("Enter the Second number:"))

    Ans = Min(No1,No2)

    print("The minimum Number is:",Ans)

if __name__=="__main__":
    main()