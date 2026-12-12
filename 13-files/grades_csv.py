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
    else:
        return "F"


students = []

try:
    with open("students.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                math = int(row["riyaziyyat"])
                physics = int(row["fizika"])
                it = int(row["informatika"])
            except ValueError:
                print(f"{reader.line_num}-cü sətir keçildi: bal düzgün deyil")
                continue
            students.append({"ad": row["ad"], "qrup": row["qrup"],
                             "riyaziyyat": math, "fizika": physics,
                             "informatika": it})
except FileNotFoundError:
    print("Belə fayl yoxdur")

# 1. Hər tələbənin orta balı və qiyməti
for s in students:
    avg = (s["riyaziyyat"] + s["fizika"] + s["informatika"]) / 3
    print(s["ad"], "-", round(avg, 1), "-", get_grade(avg))

# 2. Hər fənn üzrə ən yüksək bal
for subject in ["riyaziyyat", "fizika", "informatika"]:
    best = students[0]
    for s in students:
        if s[subject] > best[subject]:
            best = s
    print(subject, "-", best[subject], "-", best["ad"])

# 3. Hər qrupun orta balı
totals = {}
counts = {}
for s in students:
    g = s["qrup"]
    score = s["riyaziyyat"] + s["fizika"] + s["informatika"]
    if g in totals:
        totals[g] = totals[g] + score
        counts[g] = counts[g] + 3
    else:
        totals[g] = score
        counts[g] = 3

for g in totals:
    print(g, "-", round(totals[g] / counts[g], 1))