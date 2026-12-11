try:
    a = int(input("Birinci ədədi yazın: "))
    b = int(input("Ikinci ədədi yazın: "))
    result = a / b
except ValueError:
    print("Yalnız rəqəm yazın ")
except ZeroDivisionError:
    print("Sıfıra bölmək olmaz")
else:
    print(f"Nəticə: {result}") 
finally:
    print("Hesablama bitdi")       