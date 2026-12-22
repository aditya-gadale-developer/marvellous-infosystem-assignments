def DisplayReverse(no):
    for i in range(no, 0, -1):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    DisplayReverse(num)

if __name__ == "__main__":
    main()
