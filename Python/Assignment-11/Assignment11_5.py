def ChkPalindrome(no):
    original = no
    rev = 0
    while no > 0:
        digit = no % 10
        rev = (rev * 10) + digit
        no //= 10
    return original == rev

def main():
    num = int(input("Enter a number: "))
    if ChkPalindrome(num):
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()
