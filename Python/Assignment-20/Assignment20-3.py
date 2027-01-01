import threading

def ProcessEvenList(Data):
    Evens = [No for No in Data if No % 2 == 0]
    print("Even elements:", Evens)
    print("Sum of even elements:", sum(Evens))

def ProcessOddList(Data):
    Odds = [No for No in Data if No % 2 != 0]
    print("Odd elements:", Odds)
    print("Sum of odd elements:", sum(Odds))

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    EvenList = threading.Thread(target=ProcessEvenList, args=(Data,), name="EvenList")
    OddList = threading.Thread(target=ProcessOddList, args=(Data,), name="OddList")

    EvenList.start()
    OddList.start()

    EvenList.join()
    OddList.join()

if __name__ == "__main__":
    main()
