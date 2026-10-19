print("******************************")
print("kalkulačka spropitného")

celkova_cena = float(input("Zadejte celkovou cenu: "))

spropitné = int(input("Zadejte spropitné: "))
pocet_lidi = int(input("Zadejte počet lidí: "))
celkova_cena = celkova_cena + celkova_cena * spropitné / 100
print(celkova_cena)
uhrada_za_jednoho = round(celkova_cena / pocet_lidi + 0.5)
print(f"Celková cena: {celkova_cena} dělená {pocet_lidi} je po zaokrouhlení {uhrada_za_jednoho}")
print("******************************")