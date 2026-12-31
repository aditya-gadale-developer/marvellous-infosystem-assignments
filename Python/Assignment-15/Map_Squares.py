Square = lambda No:(No * No)

def main():

    Size = int(input("Enter number of elements:"))
    Data =[]
    print("Enter the Elements:")
    for i in range(Size):
        Data.append(int(input()))

    Ans = list(map(Square,Data))
    print("list of Squares:",Ans)

if __name__=="__main__":
    main()
