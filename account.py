class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Məbləğ müsbət olmalıdır")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Məbləğ müsbət olmalıdır")
        if amount > self.balance:
            raise ValueError("Balans kifayət etmir")
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def transfer(self, other_account, amount):
        self.withdraw(amount)
        other_account.deposit(amount)

    def print_history(self):
        print(f"{self.owner} hesabının tarixçəsi:")
        for i, (action, amount) in enumerate(self.history, start=1):
            print(f"{i}. {action}: {amount}")


a = BankAccount("Fazile")
b = BankAccount("Sefiqe", 50)

a.deposit(200)
a.withdraw(30)
a.transfer(b, 100)
print(a.owner, a.balance)
print(b.owner, b.balance)

try:
    a.transfer(b, 500)
except ValueError as ex:
    print("Köçürmə alınmadı:", ex)

a.print_history()
b.print_history()
