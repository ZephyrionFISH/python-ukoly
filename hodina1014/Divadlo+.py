print("=======================================================================")
print("Vítejte v divadle!")
print()
vek = int(input("Zadejte svůj věk: "))
print()
pocet_osob = int(input("Zadejte počet osob: "))
print()
den = input("Zadejte den v týdnu: ").lower()
print()


if vek < 0:
    print("Neplatný věk!")
elif pocet_osob < 1:
    print("Neplatný počet osob!")
else:
    slovo = "osoba" if pocet_osob == 1 else "osob"

    priplatek = 50 if (den == "sobota" or den == "neděle") else 0

    cena = 50 + priplatek

    celkova_cena = cena * pocet_osob

    print(f"Počet: {pocet_osob} {slovo}")
    print()
    print(f"Víkendový příplatek: {priplatek} Kč za osobu")
    print()
    print(f"Celková cena: {celkova_cena} Kč")
    print()
print("=======================================================================")