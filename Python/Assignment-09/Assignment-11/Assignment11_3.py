def SumDigits(no):
    no = abs(no)
    total = 0
    while no > 0:
        total += no % 10
        no //= 10
    return total

def main():
    num = int(input("Enter a number: "))
    ans = SumDigits(num)
    print(ans)

if __name__ == "__main__":
    main()
