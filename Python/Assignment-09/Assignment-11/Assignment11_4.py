def ReverseNumber(no):
    rev = 0
    while no > 0:
        digit = no % 10
        rev = (rev * 10) + digit
        no //= 10
    return rev

def main():
    num = int(input("Enter a number: "))
    ans = ReverseNumber(num)
    print(ans)

if __name__ == "__main__":
    main()
