class BankAccount:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} تومان واریز شد. موجودی: {self.balance}")
        else:
            print("مبلغ واریز باید مثبت باشد.")
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"{amount} تومان برداشت شد. موجودی: {self.balance}")
        else:
            print("موجودی کافی نیست یا مبلغ نامعتبر.")
acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)