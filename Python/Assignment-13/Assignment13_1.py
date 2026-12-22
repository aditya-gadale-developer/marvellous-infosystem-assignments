def AreaRectangle(length, width):
    return length * width

def main():
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    ans = AreaRectangle(l, w)
    print("Area of rectangle:", ans)

if __name__ == "__main__":
    main()
