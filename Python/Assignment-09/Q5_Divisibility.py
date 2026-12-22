def ChkDivisible(No):

    if (No % 3 == 0) and (No % 5 == 0):
        print(No, "is divisible by both 3 and 5")
    else:
        print(No, "is not divisible by both 3 and 5")


def main():

    print("Enter a number:")
    Value = int(input())

    ChkDivisible(Value)


if __name__ == "__main__":
    main()