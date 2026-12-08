fruits = ["alma", "armud", "banan", "gilas", "nar"]
try:
    number = int(input("1-dən başlayaraq rəqəm daxil edin: "))
    if number < 1:
        raise IndexError
    print(fruits[number - 1])
except ValueError:
     print("Rəqəm olmayan yazı")
except IndexError:
      print("Siyahıda olmayan nömrə")

    
      
