
import threading

def Even(No):
    print("First 10 Even Numbers are:")
    

    for i in range(1,11):
       print(i * 2, end=" ")
       
    print()   

        
def Odd(No):
    print("First 10 odd Numbers are")
    

    for i in range(1,11):
        print(i * 2-1, end=" ")
    
    print()    

        
def main():
    

    t1=threading.Thread(target=Even,args=(1,))
    t2=threading.Thread(target=Odd,args=(1,))

    t1.start()
    t2.start()
    
    t1.join()
    t2.join() 


if __name__=="__main__":
    main()
