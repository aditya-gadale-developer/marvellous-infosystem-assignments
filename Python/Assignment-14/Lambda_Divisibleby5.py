Divisible = lambda No: (No % 5 ==0)


def main():
    A = int(input("Enter the number:"))

    Ans = Divisible(A)

    print("Result:",Ans)

if __name__=="__main__":
    main()