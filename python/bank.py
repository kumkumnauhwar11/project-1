print("This is the history of your trransactions.")

class bank_details :

    def __init__(self, balance, acc):
        self.acc = acc
        self.balance = balance


    def credit( self, amt):
        self.balance += amt
        print("The amount of money credited to the" \
        "account number",  self.acc, " is: ", amt )
        print("Total balance :  ", self.get_balance())


    def debit( self, amt):
        self.balance -= amt
        print("The amount of money debited to the" \
        "account number",  self.acc, " is: ", amt )
        print("Total balance :  ", self.get_balance())
           
         
    def get_balance(self):
        return self.balance





acc_1 = bank_details(10000  , 17429)

acc_1.debit(400)
acc_1.credit(40000)