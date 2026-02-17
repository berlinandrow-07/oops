class bank_account:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance
    def deposit(self,amount):
        self.balance+= amount
        print("deposit successful")
        print("balance:", self.balance)
    def withdraw(self,amount):
        if self.balance<amount:
            print("cannot withdraw: low balance")
        else:
           print("withdraw successful")
           self.balance-= amount
           print("balance:", self.balance)
    def balances(self):
        return self.balance

class savings_account(bank_account):
    def __init__(self,account_number,balance,interest_rate,month):
        super().__init__(account_number, balance)
        self.interest_rate=interest_rate
        self.month=month

    def interest(self):
        interest=(self.balances()*self.month*self.interest_rate)/(100*12)
        return interest

class current_account(bank_account):
    def __init__(self,account_number,balance,minimum_bal):
        super().__init__(account_number, balance)
        self.minimum_bal=minimum_bal

    def withdraw(self, amount):
        if self.balance - amount >= self.minimum_bal:
            self.balance -= amount
            print("withdraw successful")
            print("balance:", self.balance)
        else:
            print("cannot withdraw: minimum balance exceed")



a=savings_account(13455566,10000,10,4)
a.deposit(500)
a.withdraw((200))
print(f"The savings account number {a.account_number} has a balance of {a.balance}, and the interest amount is {a.interest()} for {a.month} month.")
print("----------------------------------------------------------------------------------")
b=current_account(1452526,120000,1000)
b.deposit(5000)
b.withdraw((20000))
print(f"The savings account number {b.account_number} has a balance of {b.balance}")



