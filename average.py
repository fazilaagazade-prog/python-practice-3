accepted = 0
rejected = 0
total = 0
while True:
    text = input("Bal yazın (dayanmaq üçün stop): ")
    if text == "stop":
        break
    try:
        score = int(text)
        if score < 0 or score > 100:
            raise ValueError
    except ValueError:
        print("Bu bal qəbul edilmədi")
        rejected += 1
    else:
        accepted += 1
        total += score

if accepted == 0:
    print("Bal daxil edilmədi")
else:
    print("Qəbul olunan bal sayı:", accepted)
    print("Orta bal:", total / accepted)
    print("Rədd edilən yazı sayı:", rejected)