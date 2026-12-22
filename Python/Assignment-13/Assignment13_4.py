def PrintBinary(no):
    if no == 0:
        print(0)
        return
    binary = ""
    while no > 0:
        binary = str(no % 2) + binary
        no //= 2
    print(binary)

def main():
    num = int(input("Enter a number: "))
    PrintBinary(num)

if __name__ == "__main__":
    main()
