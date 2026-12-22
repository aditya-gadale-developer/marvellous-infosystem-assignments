def Square(No):

    Ans = No * No

    return Ans


def main():

    print("Enter a number:")
    Value = int(input())

    Result = Square(Value)

    print("Square is:", Result)


if __name__ == "__main__":
    main()