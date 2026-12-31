from functools import reduce
AddElements = lambda A,B: A + B

def main():
    Size = int(input("Enter the number of elements:"))

    Data = []

    print("Enter the Elements:")

    for i in range(Size):
        Data.append(int(input()))

    Ans = reduce(AddElements,Data)
    print("Addition of all elements:",Ans)

if __name__=="__main__":
    main()