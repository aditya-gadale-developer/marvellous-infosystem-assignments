def Arithmetic(no1, no2):
    print("Addition:", no1 + no2)
    print("Subtraction:", no1 - no2)
    print("Multiplication:", no1 * no2)
    if no2 != 0:
        print("Division:", no1 / no2)
    else:
        print("Division: Cannot divide by zero")

def main():
    val1 = int(input("Enter first number: "))
    val2 = int(input("Enter second number: "))
    Arithmetic(val1, val2)

if __name__ == "__main__":
    main()
