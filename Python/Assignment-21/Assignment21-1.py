import threading

def ChkPrime(No):
    if No <= 1:
        return False
    for i in range(2, (No // 2) + 1):
        if No % i == 0:
            return False
    return True

def DisplayPrime(Data):
    Primes = [No for No in Data if ChkPrime(No)]
    print("Prime numbers:", Primes)

def DisplayNonPrime(Data):
    NonPrimes = [No for No in Data if not ChkPrime(No)]
    print("Non-prime numbers:", NonPrimes)

def main():
    Size = int(input("Enter number of elements: "))
    Data = []

    print("Enter the elements:")
    for i in range(Size):
        Data.append(int(input()))

    Prime = threading.Thread(target=DisplayPrime, args=(Data,), name="Prime")
    NonPrime = threading.Thread(target=DisplayNonPrime, args=(Data,), name="NonPrime")

    Prime.start()
    NonPrime.start()

    Prime.join()
    NonPrime.join()

if __name__ == "__main__":
    main()
