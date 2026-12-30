print("Witaj w mojej przychodni!")

pacjenci =[]

while True:
    
    print("""Którą akcję chcesz wykonać?:
      p - pobierz dane z klawiatury
      w - wyświetl dane na ekranie
      z - zapisz dane do pliku 
      k - koniec działania programu""")

    output = input("\nWybierz akcję: ").strip().lower()
    
    if output == "p":
        while True:
            imie = input("Podaj imie: ").strip()
            if imie == "":
                print("Nie wpisaleś imienia, zrób to ponownie: ")
                continue
            break
    
        while True:
            nazwisko = input("Podaj nazwisko: ").strip()
            if nazwisko == "":
                print("Nie wpisaleś nazwiska, zrób to ponownie: ")
                continue
            break
    
        while True:
            try:
                waga = float(input("Podaj wagę: "))
                if waga < 1 or waga > 200:
                    print("Waga musi byc w przedziale od 1 do 200 kg")
                    continue
                break
            except ValueError:
                print("Waga musi być liczbą")
                continue
    
        while True:
            try:
                wzrost = float(input("Podaj wzrost: "))
                if wzrost < 40 or wzrost > 240:
                    print("Wzrost musi być w przedziale od 40 do 240 cm")
                    continue
                break
            except ValueError:
                print("Wzrost musi być liczbą")
    
        pacjenci.append([imie, nazwisko, waga, wzrost])
        print("\nDodano pacjenta: " + imie + " " + nazwisko + " " + str(waga) + " " + str(wzrost) + "\n")
    
    elif output == "w":
        if not pacjenci:
            print("Brak danych o pacjentach do wyświetlenia. Najpierw wykonaj akcję p!")
        else:
            for pacjent in pacjenci:
                for dane in pacjent:
                    print(dane)
   
    elif output == "z":
        if not pacjenci:
            print("Brak danych o pacjentach do zapisania. Najpierw wykonaj akcję p!")
        else:
            with open("wynik.txt", "w", encoding = "utf-8") as file:
                for pacjent in pacjenci:   
                    for dane in pacjent:  
                        file.write(str(dane) + "\n")
            print("Zapisano dane pacjentów do pliku wynik.txt!\n")
        
    elif output == "k":
        print("Koniec działania programu \nDo widzenia!")
        break
        
    else:
        print("Niepoprawna akcja, wybierz p, w, z lub k")
        

