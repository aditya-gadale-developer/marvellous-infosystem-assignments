import threading

def ComputeSum(Data, Results):
    Total = 0
    for No in Data:
        Total = Total + No
    Results["Sum"] = Total

def ComputeProduct(Data, Results):
    Product = 1
    for No in Data:
        Product = Product * No
    Results["Product"] = Product

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    Results = {}

    Thread1 = threading.Thread(target=ComputeSum, args=(Data, Results), name="Thread1")
    Thread2 = threading.Thread(target=ComputeProduct, args=(Data, Results), name="Thread2")

    Thread1.start()
    Thread2.start()

    Thread1.join()
    Thread2.join()

    print("Sum of elements:", Results["Sum"])
    print("Product of elements:", Results["Product"])

if __name__ == "__main__":
    main()
