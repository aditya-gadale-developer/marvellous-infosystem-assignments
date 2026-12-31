def Maximum(Data):
    MaxNo = Data[0]
    for No in Data:
        if No > MaxNo:
            MaxNo = No
    return MaxNo

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    Ret = Maximum(Data)
    print("Output:", Ret)

if __name__ == "__main__":
    main()
