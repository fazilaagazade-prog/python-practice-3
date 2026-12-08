contacts = {"Aysel": "050-111-22-33", "Murad": "055-444-55-66", "Leyla": "070-777-88-99"}
while True:
    name = input("Adınızı yazın: ")
    if name == "stop":
        break
    try:
        print(contacts[name])
    except KeyError:
        print("Bu ad kitabçada yoxdur")
