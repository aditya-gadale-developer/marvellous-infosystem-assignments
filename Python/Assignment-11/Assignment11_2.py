def CountDigits(no):
    no = abs(no)
    if no == 0:
        return 1
    count = 0
    while no > 0:
        count += 1
        no //= 10
    return count

def main():
    num = int(input("Enter a number: "))
    ans = CountDigits(num)
    print(ans)

if __name__ == "__main__":
    main()
