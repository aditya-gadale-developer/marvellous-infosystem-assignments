def ChkEven(No):
    if(No % 2 ==0):
        print("it is Even number")
    else:
        print("it is odd number")

def main():
    value = int(input("Enter the number"))

    ChkEven(value)

if __name__=="__main__":
    main()