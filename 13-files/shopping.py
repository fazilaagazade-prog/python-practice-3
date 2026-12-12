import csv
import json

try:
    with open("shopping.json", encoding="utf-8") as f:
        items = json.load(f)
except FileNotFoundError:
    items = []
except json.JSONDecodeError:
    print("Fayl korlanıb, boş siyahı ilə başlanır")
    items = []


def save():
    with open("shopping.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


while True:
    choice = input("1. Məhsul əlavə et\n2. Alındı kimi işarələ\n3. Siyahını göstər\n4. CSV-yə ixrac et\n5. Çıxış\nSeçim: ")

    if choice == "1":
        name = input("Məhsulun adı: ")
        try:
            amount = int(input("Miqdar: "))
            price = float(input("Qiymət: "))
        except ValueError:
            print("Miqdar və qiymət rəqəm olmalıdır")
            continue
        items.append({"ad": name, "miqdar": amount, "qiymət": price, "alınıb": False})
        save()

    elif choice == "2":
        name = input("Hansı məhsul alındı? ")
        found = False
        for item in items:
            if item["ad"] == name:
                item["alınıb"] = True
                found = True
        if found:
            save()
        else:
            print("Belə məhsul yoxdur")

    elif choice == "3":
        if items == []:
            print("Siyahı boşdur")
        for item in items:
            mark = " "
            if item["alınıb"]:
                mark = "✓"
            print(mark, item["ad"], "-", item["miqdar"], "əd. -", item["qiymət"], "AZN")

    elif choice == "4":
        with open("shopping_export.csv", "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=["ad", "miqdar", "qiymət", "alınıb"])
            writer.writeheader()
            writer.writerows(items)
        print("shopping_export.csv yaradıldı")

    elif choice == "5":
        break