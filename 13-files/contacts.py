import json
import os

try:
    with open("contacts.json", encoding="utf-8") as f:
        contacts = json.load(f)
except FileNotFoundError:
    contacts = {}
except json.JSONDecodeError:
    print("Fayl korlanıb, boş siyahı ilə başlanır")
    contacts = {}


def save():
    # əvvəl köhnə faylın ehtiyat nüsxəsi
    if os.path.exists("contacts.json"):
        with open("contacts.json", encoding="utf-8") as f:
            old = f.read()
        with open("contacts_backup.json", "w", encoding="utf-8") as f:
            f.write(old)
    # sonra yeni məlumat
    with open("contacts.json", "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)


while True:
    choice = input("1. Göstər\n2. Əlavə et\n3. Sil\n4. Axtar\n5. Çıxış\nSeçim: ")

    if choice == "1":
        if contacts == {}:
            print("Kontakt yoxdur")
        for name in contacts:
            print(name, "-", contacts[name])

    elif choice == "2":
        name = input("Ad: ")
        phone = input("Nömrə: ")
        contacts[name] = phone
        save()

    elif choice == "3":
        name = input("Silinəcək ad: ")
        if name in contacts:
            del contacts[name]
            save()
        else:
            print("Belə kontakt yoxdur")

    elif choice == "4":
        name = input("Axtarılan ad: ")
        if name in contacts:
            print(name, "-", contacts[name])
        else:
            print("Tapılmadı")

    elif choice == "5":
        break
