from functools import reduce
Max = lambda A,B: A if A > B else B

def main():
    Size = int(input("Enter the  number of Elemnets:"))

    Data = []

    print("Enter the Elements:")

    for i in range(Size):
        Data.append(int(input()))

    Ans = reduce(Max,Data)
    print("the Data after reduce:",Ans)

if __name__=="__main__":
    main()