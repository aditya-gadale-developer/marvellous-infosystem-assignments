SquareOdd = lambda No:(No % 2 != 0)
    

def main():
    Size = int(input("Enter the number of elements:"))

    Data = []

    print("Enter the Elements:")

    for i in range(Size):
        Data.append(int(input()))

    Ans = list(filter(SquareOdd,Data))
    print("the Data After Filter:",Ans)

if __name__=="__main__":
    main()