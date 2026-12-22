def PrintEven(no):
    for i in range(2, no + 1, 2):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintEven(num)

if __name__ == "__main__":
    main()
