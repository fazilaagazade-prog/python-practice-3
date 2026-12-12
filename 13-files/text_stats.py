import os
import string

while True:
    ad = input("Fayl adı: ")

    if os.path.exists(ad):
        with open(ad, encoding="utf-8") as f:
            text = f.read()
        break

    print("Belə fayl yoxdur")
    answer = input("Yeni fayl yaradılsın? (b/x): ")
    if answer == "b":
        line = input("Fayla yazılacaq mətn: ")
        with open(ad, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        print(ad, "faylı yaradıldı")
        text = line + "\n"
        break

lines = text.splitlines()

one_line = text.replace("\n", "")
with_spaces = len(one_line)
without_spaces = len(one_line.replace(" ", ""))

clean = text.lower()
for p in string.punctuation:
    clean = clean.replace(p, "")
words = clean.split()

print("Sətir sayı:", len(lines))
print("Söz sayı:", len(words))
print("Simvol sayı (boşluqlarla):", with_spaces)
print("Simvol sayı (boşluqsuz):", without_spaces)

if len(words) > 0:
    counts = {}
    for w in words:
        if w in counts:
            counts[w] = counts[w] + 1
        else:
            counts[w] = 1
    longest = max(words, key=len)
    most_common = max(counts, key=counts.get)
    print("Ən uzun söz:", longest)
    print("Ən çox təkrarlanan söz:", most_common, "-", counts[most_common], "dəfə")
