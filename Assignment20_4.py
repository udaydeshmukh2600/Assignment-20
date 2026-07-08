import threading

def Small(Data):

    Count = 0

    for ch in Data:
        if ch.islower():
            Count = Count + 1

    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)
    print("Small letters:", Count)
    print()


def Capital(Data):

    Count = 0

    for ch in Data:
        if ch.isupper():
            Count = Count + 1

    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)
    print("Capital letters:", Count)
    print()


def Digits(Data):

    Count = 0

    for ch in Data:
        if ch.isdigit():
            Count = Count + 1

    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)
    print("Digits:", Count)
    print()


def main():

    Value = input("Enter String: ")

    t1 = threading.Thread(target=Small, args=(Value,), name="Small")
    t2 = threading.Thread(target=Capital, args=(Value,), name="Capital")
    t3 = threading.Thread(target=Digits, args=(Value,), name="Digits")

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()


if __name__ == "__main__":
    main()