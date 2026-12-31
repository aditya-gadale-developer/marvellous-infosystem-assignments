def Addition(Data):
    Total = 0
    for No in Data:
        Total = Total + No
    return Total

def main():
    size = int(input("Enter number of Elements:"))
    Data =[]

    print("Enter the Elements:")
    for i in range(size):
        Data.append(int(input()))

    Ret = Addition(Data)
    print("output:",Ret)

if __name__=="__main__":
    main()