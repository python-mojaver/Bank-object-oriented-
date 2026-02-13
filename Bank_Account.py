# class_Object Oriented programing

#class_Object
class BalanceException(Exception):
    pass 

class BankAccount :
    def __init__(self , initialAmont , actName):
        self.balance = initialAmont
        self.name = actName
        print(f"\nAccount {self.name} created.\nBalance = {self.balance : .2f}")
   
    def getbalance (self):
        print(f"Account {self.name} balance = { self.balance:.2f}" )
    
    def deposite (self , ammount) :
        self.balance = self.balance + ammount
       # print("\nDeposit complete.Account{self.name} balance = {self.balance}")
        print("\nDeposit complete.")
        self.getbalance()

    def checkTranstiction(self , amount) :
        if self.balance >= amount :
            return 
        else:
            raise BalanceException (f"Sorry account {self.name} only  has Balance of ${self.balance}")

 
    def withdraw (self , amount) :
        try:
            self.checkTranstiction (amount)
            self.balance = self.balance - amount 
            print("\nwithdraw is complete")
            self.getbalance()
        except BalanceException as error :
            print(f"\nwithdraw is interupted ; {error} ")


        

