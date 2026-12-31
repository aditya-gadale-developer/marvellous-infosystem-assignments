Largest = lambda A,B,C: A if (A>=B)and(A>=C)else(B if B>=C else C)
def main():
    No1 =int(input("Enter the first number:"))
    No2 =int(input("Enter the Second number:"))
    No3 =int(input("Enter the Third number:"))

    Ans = Largest(No1,No2,No3)

    print("largest number is:",Ans)

if __name__=="__main__":
    main()
    

        