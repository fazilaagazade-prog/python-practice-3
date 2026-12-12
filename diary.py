from datetime import datetime

while True:
    choice = input("1. Yeni qeyd\n2. Bütün qeydləri göstər\n3. Sözə görə axtar\n4. Çıxış\nSeçim: ")

    if choice == "1":
        note = input("Bu gün nə etdin? ")
        now = datetime.now().strftime("[%d.%m.%Y %H:%M]")
        with open("diary.txt", "a", encoding="utf-8") as f:
            f.write(now + " " + note + "\n")

    elif choice == "2":
        try:
            with open("diary.txt", encoding="utf-8") as f:
                print(f.read())
        except FileNotFoundError:
            print("Hələ qeyd yoxdur")

    elif choice == "3":
        word = input("Axtarılan söz: ")
        try:
            with open("diary.txt", encoding="utf-8") as f:
                for line in f:
                    if word.lower() in line.lower():
                        print(line.strip())
        except FileNotFoundError:
            print("Hələ qeyd yoxdur")

    elif choice == "4":
        break