def ChkPrime(no):
    if no <= 1:
        return False
    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False
    return True

def main():
    num = int(input("Enter a number: "))
    if ChkPrime(num):
        print("Prime Number")
    else:
        print("Not a Prime Number")

if __name__ == "__main__":
    main()
