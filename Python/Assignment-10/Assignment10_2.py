def SumNatural(no):
    total = 0
    for i in range(1, no + 1):
        total += i
    return total

def main():
    num = int(input("Enter a number: "))
    ans = SumNatural(num)
    print(ans)

if __name__ == "__main__":
    main()
