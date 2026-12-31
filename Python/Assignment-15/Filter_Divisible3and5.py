Divisible = lambda No: (No % 3 == 0 and No % 5 == 0)
def main():
    Size = int(input("Enter number of elements: "))
    Data = []
    print("Enter the numbers:")
    for i in range(Size):
        Data.append(int(input()))

    Ret = list(filter(Divisible, Data))
    print("Numbers divisible by both 3 and 5:", Ret)

if __name__ == "__main__":
    main()
