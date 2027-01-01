import threading

def SumEvenFactors(No):
    Total = 0
    for i in range(1, (No // 2) + 1):
        if No % i == 0 and i % 2 == 0:
            Total = Total + i
    print("Sum of even factors:", Total)

def SumOddFactors(No):
    Total = 0
    for i in range(1, (No // 2) + 1):
        if No % i == 0 and i % 2 != 0:
            Total = Total + i
    print("Sum of odd factors:", Total)

def main():
    Value = int(input("Enter integer number: "))

    EvenFactor = threading.Thread(target=SumEvenFactors, args=(Value,), name="EvenFactor")
    OddFactor = threading.Thread(target=SumOddFactors, args=(Value,), name="OddFactor")

    EvenFactor.start()
    OddFactor.start()

    EvenFactor.join()
    OddFactor.join()

    print("Exit from main")

if __name__ == "__main__":
    main()
