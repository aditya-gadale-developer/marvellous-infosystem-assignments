import threading

def CountSmall(Text):
    Count = sum(1 for Ch in Text if Ch.islower())
    print(f"[{threading.current_thread().name} | ID: {threading.get_ident()}] Lowercase characters: {Count}")

def CountCapital(Text):
    Count = sum(1 for Ch in Text if Ch.isupper())
    print(f"[{threading.current_thread().name} | ID: {threading.get_ident()}] Uppercase characters: {Count}")

def CountDigits(Text):
    Count = sum(1 for Ch in Text if Ch.isdigit())
    print(f"[{threading.current_thread().name} | ID: {threading.get_ident()}] Numeric digits: {Count}")

def main():
    UserStr = input("Enter a string: ")

    Small = threading.Thread(target=CountSmall, args=(UserStr,), name="Small")
    Capital = threading.Thread(target=CountCapital, args=(UserStr,), name="Capital")
    Digits = threading.Thread(target=CountDigits, args=(UserStr,), name="Digits")

    Small.start()
    Capital.start()
    Digits.start()

    Small.join()
    Capital.join()
    Digits.join()

if __name__ == "__main__":
    main()
