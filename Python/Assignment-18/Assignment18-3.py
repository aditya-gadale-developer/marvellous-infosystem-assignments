def Minimum(Data):
    MinNo = Data[0]
    for No in Data:
        if No < MinNo:
            MinNo = No
    return MinNo

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    Ret = Minimum(Data)
    print("Output:", Ret)

if __name__ == "__main__":
    main()
