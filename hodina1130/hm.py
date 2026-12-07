

def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"

def preved_soustavu(cislo, zaklad):

    if cislo < 0:
        return None

    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None

    if cislo == 0:
        return "0"

    vysledek = ""

    while cislo > 0:
        zbytek = cislo % zaklad
        cifra = cifra_na_znak(zbytek)
        vysledek = cifra + vysledek
        cislo = cislo // zaklad

    return vysledek



print("DEC\tBIN\tOCT\tHEX")
print("-------------------------------")

cislo = 0

while cislo <= 20:
    binarni = preved_soustavu(cislo, 2)
    osmickova = preved_soustavu(cislo, 8)
    desitkova = preved_soustavu(cislo, 10)
    sestnactkova = preved_soustavu(cislo, 16)

    print(str(cislo) + "\t" + binarni + "\t" +
          osmickova + "\t" + sestnactkova)

    cislo = cislo + 1



print()
print("Test neplatneho cisla:",
      preved_soustavu(-5, 2))

print("Test neplatneho zakladu:",
      preved_soustavu(10, 5))
