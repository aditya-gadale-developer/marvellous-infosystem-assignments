from functools import reduce

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    print("Input List =", Data)

    FData = list(filter(lambda No: (No >= 70 and No <= 90), Data))
    print("List after filter =", FData)

    MData = list(map(lambda No: No + 10, FData))
    print("List after map =", MData)

    if len(MData) > 0:
        RData = reduce(lambda A, B: A * B, MData)
        print("Output of reduce =", RData)
    else:
        print("No numbers found between 70 and 90.")

if __name__ == "__main__":
    main()
