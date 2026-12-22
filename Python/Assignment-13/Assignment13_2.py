import math

def AreaCircle(radius):
    return math.pi * (radius ** 2)

def main():
    r = float(input("Enter radius: "))
    ans = AreaCircle(r)
    print("Area of circle:", round(ans, 2))

if __name__ == "__main__":
    main()
