String = lambda A : len(A) > 5

def main():
    Size =int(input("Enter the number of Strings:"))

    Data =[]

    print("Enter the String:")

    for i in range(Size):
        Data.append(input())

    Ans = list(filter(String,Data))
    print("the Strings with greater Size number:",Ans)

if __name__=="__main__":
    main()
