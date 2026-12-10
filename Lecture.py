class Bank: 

    def __init__(self, balance, account):
        self.balance = balance
        self.account = account
    
    def debit(self, amount):
        self.balance -= amount
        print("rs.", amount,"is debited from your account", self.account, " your remaining balance is ", self.balance) 
    
    def credit(self, amount):
        self.balance += amount
        print("rs.", amount,"is debited from your account", self.account, " your remaining balance is ", self.balance) 
    @staticmethod
    def bal():
        print(" your balance is ", self.balance) 

bal = int(input("enter your balance: "))
acc = int(input("enter your account no: "))
P1 = Bank(bal, acc)

P1.debit(45000)
P1.credit(5000)
P1.bal()



