def PrintOdd(no):
    for i in range(1, no + 1, 2):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintOdd(num)

if __name__ == "__main__":
    main()
