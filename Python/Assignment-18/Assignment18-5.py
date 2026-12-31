def ChkPrime(No):
    if No <= 1:
        return False
    for i in range(2, (No // 2) + 1):
        if No % i == 0:
            return False
    return True
import MarvellousNum

def ListPrime(Data):
    Total = 0
    for No in Data:
        if MarvellousNum.ChkPrime(No) == True:
            Total = Total + No
    return Total

def main():
    Size = int(input("Number of elements : "))
    Data = []

    print("Input Elements :")
    for i in range(Size):
        Data.append(int(input()))

    Ret = ListPrime(Data)
    print("Output :", Ret)

if __name__ == "__main__":
    main()
