import threading

def DisplayMax(Data):
    MaxNo = Data[0]
    for No in Data:
        if No > MaxNo:
            MaxNo = No
    print("Maximum element:", MaxNo)

def DisplayMin(Data):
    MinNo = Data[0]
    for No in Data:
        if No < MinNo:
            MinNo = No
    print("Minimum element:", MinNo)

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    Thread1 = threading.Thread(target=DisplayMax, args=(Data,), name="Thread1")
    Thread2 = threading.Thread(target=DisplayMin, args=(Data,), name="Thread2")

    Thread1.start()
    Thread2.start()

    Thread1.join()
    Thread2.join()

if __name__ == "__main__":
    main()
