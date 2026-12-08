while True:
    try:
        age = int(input("Yaşınızı yazın: "))
        if age < 0 or age > 120:
            print("Belə yaş ola bilməz")
        else:
            print(f"Siz 2026-cı ildə {age} yaşınız var")
            break
    except ValueError:
        print("Zəhmət olmasa rəqəm yazın")