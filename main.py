class bank_account:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance
    def deposit(self,amount):
        self.balance+= amount
        print(self.balance)
    def withdraw(self,amount):
        if self.balance<amount:
            print("lowbalance")
        else:
           self.balance-= amount
    def balances(self):
        return self.balance
class savings_account(bank_account):
    intersest_rate=10
    def interest(self):
        month=4
        interest=(self.balances()*month*self.intersest_rate)/(100*12)
        print (interest)

class current_account(bank_account):
    minimum_bal = 10000

    def withdraw(self, amount):
        if self.balance - amount >= self.minimum_bal:
            self.balance -= amount
            print("withdraw successful")
            print("balance:", self.balance)
        else:
            print("cannot withdraw: minimum balance required")



# a=savings_account(13455566,4577867)
# a.deposit(2)
# print(a.interest())
b=current_account(123578876,19359)


b.withdraw(10000)
