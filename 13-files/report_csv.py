import csv


def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    elif score >= 50:
        return "E"
    else:
        return "F"


rows = []

try:
    with open("students.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                math = int(row["riyaziyyat"])
                physics = int(row["fizika"])
                it = int(row["informatika"])
            except ValueError:
                continue
            avg = round((math + physics + it) / 3, 2)
            if avg < 51:
                status = "kəsildi"
            else:
                status = "keçdi"
            rows.append({"ad": row["ad"], "orta_bal": avg,
                         "qiymət": get_grade(avg), "status": status})
except FileNotFoundError:
    print("Belə fayl yoxdur")

rows.sort(key=lambda r: r["orta_bal"], reverse=True)

with open("report.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["ad", "orta_bal", "qiymət", "status"])
    writer.writeheader()
    writer.writerows(rows)

print("report.csv yaradıldı")