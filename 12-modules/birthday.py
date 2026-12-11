from datetime import date

while True:
    text = input("Doğum tarixi (GG.AA.İİİİ): ")
    try:
        parts = text.split(".")
        day = int(parts[0])
        month = int(parts[1])
        year = int(parts[2])
        born = date(year, month, day)
        break
    except ValueError:
        print("Tarix səhvdir, yenidən yaz")
    except IndexError:
        print("Tarix səhvdir, yenidən yaz")