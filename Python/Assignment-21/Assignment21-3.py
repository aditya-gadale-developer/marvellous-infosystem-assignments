import threading

Counter = 0
LockObj = threading.Lock()

def IncrementCounter(Iterations):
    global Counter
    for i in range(Iterations):
        with LockObj:
            Counter = Counter + 1

def main():
    Iterations = int(input("Enter number of increments per thread: "))

    Thread1 = threading.Thread(target=IncrementCounter, args=(Iterations,), name="Thread1")
    Thread2 = threading.Thread(target=IncrementCounter, args=(Iterations,), name="Thread2")
    Thread3 = threading.Thread(target=IncrementCounter, args=(Iterations,), name="Thread3")

    Thread1.start()
    Thread2.start()
    Thread3.start()

    Thread1.join()
    Thread2.join()
    Thread3.join()

    print("Final value of shared counter:", Counter)

if __name__ == "__main__":
    main()
