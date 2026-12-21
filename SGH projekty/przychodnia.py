print("Witaj w mojej przychodni!")

pacjenci =[]

while True:
    
    print("""Którą akcję chcesz wykonać?:
      p - pobierz dane z klawiatury
      w - wyswietl dane na ekranie
      z - zapisz dane do pliku 
      k - koniec dzialania programu""")

    output = input("\nWybierz akcje: ").strip().lower()
    
    if output == "p":
        while True:
            imie = input("Podaj imie: ").strip()
            if imie == "":
                print("Nie wpisales imienia, zrob to ponownie: ")
                continue
            break
    
        while True:
            nazwisko = input("Podaj nazwisko: ").strip()
            if nazwisko == "":
                print("Nie wpisales nazwiska, zrob to ponownie: ")
                continue
            break
    
        while True:
            try:
                waga = int(input("Podaj wage: "))
                if waga < 1 or waga > 200:
                    print("Waga musi byc w przedziale od 1 do 200 kg")
                    continue
                break
            except ValueError:
                print("Waga musi byc liczba")
                continue
    
        while True:
            try:
                wzrost = int(input("Podaj wzrost: "))
                if wzrost < 40 or wzrost > 240:
                    print("Wzrost musi byc w przedziale od 40 do 240 cm")
                    continue
                break
            except ValueError:
                print("Wzrost musi byc liczba")
    
        pacjenci.append([imie, nazwisko, waga, wzrost])
        print("Dodano pacjenta: " + imie + " " + nazwisko + " " + str(waga) + " " + str(wzrost) + "\n")
    
    elif output == "w":
        if not pacjenci:
            print("Brak danych o pacjentach do wyświetlenia. Najpierw wykonaj akcje p!")
        else:
            for pacjent in pacjenci:
                for dane in pacjent:
                    print(dane)
   
    elif output == "z":
        if not pacjenci:
            print("Brak danych o pacjentach do zapisania. Najpierw wykonaj akcję p!")
        else:
            with open("wynik.txt", "w") as file:
                for pacjent in pacjenci:   
                    for dane in pacjent:  
                        file.write(str(dane) + "\n")
            print("Zapisano dane pacjentow do pliku wynik.txt!\n")
        
    elif output == "k":
        print("Koniec dzialania programu \nDo widzenia!")
        break
        
    else:
        print("Niepoprawna akcja, wybierz p, w, z lub k")
        

