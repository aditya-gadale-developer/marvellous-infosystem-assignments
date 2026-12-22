def PrintFactors(no):
    for i in range(1, no + 1):
        if no % i == 0:
            print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintFactors(num)

if __name__ == "__main__":
    main()
