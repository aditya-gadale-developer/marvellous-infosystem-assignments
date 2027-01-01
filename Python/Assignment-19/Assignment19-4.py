from functools import reduce

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    print("Input List =", Data)

    FData = list(filter(lambda No: (No % 2 == 0), Data))
    print("List after filter =", FData)

    MData = list(map(lambda No: No * No, FData))
    print("List after map =", MData)

    RData = reduce(lambda A, B: A + B, MData)
    print("Output of reduce =", RData)

if __name__ == "__main__":
    main()
