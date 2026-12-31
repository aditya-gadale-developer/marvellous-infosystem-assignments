Squares = lambda No:(No % 2 ==0)

def main():
    Size = int(input("Enter the number fo elements:"))

    Data =[]

    print("Enter the numbers:")

    for i in range(Size):
        Data.append(int(input()))

    Ans = list(filter(Squares,Data))
    print("the list After Filter:",Ans)

if __name__=="__main__":
    main()