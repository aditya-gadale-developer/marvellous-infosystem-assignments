def Frequency(Data, SearchNo):
    Count = 0
    for No in Data:
        if No == SearchNo:
            Count = Count + 1
    return Count

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    Target = int(input("Element to search: "))
    Ret = Frequency(Data, Target)
    print("Output:", Ret)

if __name__ == "__main__":
    main()
