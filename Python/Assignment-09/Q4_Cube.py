def Cube(No):

    Ans = No * No * No

    return Ans


def main():

    print("Enter a number:")
    Value = int(input())

    Result = Cube(Value)

    print("Cube is:", Result)


if __name__ == "__main__":
    main()