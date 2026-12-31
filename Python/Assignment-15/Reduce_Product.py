
from functools import reduce
product = lambda A, B: A * B
def main():
    Size = int(input("Enter number of elements: "))
    Data = []
    print("Enter the numbers:")
    for i in range(Size):
        Data.append(int(input()))

    Ret = reduce(product, Data)
    print("Product of all elements:", Ret)

if __name__ == "__main__":
    main()
