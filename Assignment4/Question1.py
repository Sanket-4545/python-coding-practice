# Q1. Create a BankAccount class with attributes account_number, owner_name, and balance. 
# Add methods to deposit, withdraw, and check balance. 
# Concept: Classes & Objects 

class BankAccount:
    def __init__(self,account_number,owner_name,balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposite(self,ammount):
        if ammount > 0:
            self.balance += ammount

    def withdraw(self,ammount):
        if ammount <= 0:
            print("Please enter the Positive ammount")
        elif ammount > self.balance:
            print("Not efficient blance")
        else :
            self.balance -= ammount
            

    def check_balance(self):
        print("Your Balance is:", self.balance)

a1 = BankAccount("1234MPoo05","Sanket",1000 )
a1.deposite(500)
a1.withdraw(200)
a1.check_balance()
