Max = lambda A,B:A if A > B else B
def main():
    No1 = int(input("Enter the first Number:"))
    No2 = int(input("Enter the Second Number:"))

    Ans = Max(No1,No2)

    print("Maximum number is:",Ans)

if __name__=="__main__":
    main()