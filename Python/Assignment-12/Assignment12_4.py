def DisplayForward(no):
    for i in range(1, no + 1):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    DisplayForward(num)

if __name__ == "__main__":
    main()
