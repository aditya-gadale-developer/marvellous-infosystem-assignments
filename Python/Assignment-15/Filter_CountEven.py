CountEven = lambda No: (No % 2 == 0)
def main():
    Size = int(input("Enter number of elements: "))
    Data = []
    print("Enter the numbers:")
    for i in range(Size):
        Data.append(int(input()))

    EvenList = list(filter(CountEven, Data))
    print("Count of even numbers:", len(EvenList))

if __name__ == "__main__":
    main()
