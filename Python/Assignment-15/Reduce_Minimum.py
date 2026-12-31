from functools import reduce
Min = lambda A,B: A if A < B else B

def main():
    Size = int(input("Enter the  number of Elemnets:"))

    Data = []

    print("Enter the Elements:")

    for i in range(Size):
        Data.append(int(input()))

    Ans = reduce(Min,Data)
    print("the Data after reduce:",Ans)

if __name__=="__main__":
    main()