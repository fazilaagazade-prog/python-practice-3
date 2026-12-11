import random
import string
def generate_password(length=12):
    if length < 8:
        raise ValueError("Şifrə ən azı 8 simvol olmalıdır")
    big = random.choice(string.ascii_uppercase)
    small = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    symbol = random.choice(string.punctuation)
    password = [big, small, digit, symbol]
    all_chars = string.ascii_letters + string.digits + string.punctuation
    for i in range(length - 4):
         password.append(random.choice(all_chars))
    random.shuffle(password)
    return "".join(password)
text = input("Şifrə uzunluğu: ")
try:
    length = int(text)
    print(generate_password(length))
except ValueError as e:
    print("Xəta:", e)
    