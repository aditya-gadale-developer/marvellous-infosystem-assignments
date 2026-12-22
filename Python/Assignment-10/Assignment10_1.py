def PrintTable(no):
    for i in range(1, 11):
        print(no * i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintTable(num)

if __name__ == "__main__":
    main()
