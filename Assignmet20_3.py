import threading
def EvenList(Data):

    Sum = 0

    print("Even Elements are:")

    for i in Data:
        if i % 2 == 0:
            print(i, end=" ")
            Sum = Sum + i

    print()
    print("Sum of Even Elements:", Sum)


def OddList(Data):

    Sum = 0

    print("Odd Elements are:")

    for i in Data:
        if i % 2 != 0:
            print(i, end=" ")
            Sum = Sum + i

    print()
    print("Sum of Odd Elements:", Sum)



def main():
    Size=int(input("Enter a total number of elements:" ))
    Data=[]

    for i in range(Size):
        No = int(input("Enter Number: "))
        Data.append(No)
    
    t1=threading.Thread(target=EvenList,args=(Data,))
    t2=threading.Thread(target=OddList,args=(Data,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


if __name__=="__main__":
    main()