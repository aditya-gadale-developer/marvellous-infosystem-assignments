def ChkPerfect(no):
    if no <= 1:
        return False
    divisor_sum = 0
    for i in range(1, (no // 2) + 1):
        if no % i == 0:
            divisor_sum += i
    return divisor_sum == no

def main():
    num = int(input("Enter a number: "))
    if ChkPerfect(num):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()
