def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Məbləğ müsbət olmalıdır")
    if amount > balance:
        raise ValueError("Balansda kifayət qədər pul yoxdur")
    return balance - amount
balance = 500
for _ in range(3):
    try:
        amount = int(input("Çıxarmaq istədiyiniz məbləği yazın: "))
        balance = withdraw(balance, amount)
        print(f"Yeni balans: {balance}")
    except ValueError as e:
        print(e)
        
    