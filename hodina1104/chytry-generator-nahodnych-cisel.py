print("=============================================================")
print()
print("vyber si číslo od 1 do 100.")
print()
print("A já ho zkusím uhodnout uhodnout.")
print()
print("Odpovídej: v = větší, m = menší, s = správně.")

dole = 1
nahore = 100

pokusy = 0
odpoved = ""

while odpoved != "s":
    tip = (dole + nahore) // 2
    pokusy += 1

    print("Můj tip je:", tip)
    odpoved = input("Je číslo větší (v), menší (m), nebo správně (s)? ")

    if odpoved == "v":
        dole = tip + 1
    elif odpoved == "m":
        nahore = tip - 1
    elif odpoved == "s":
        print("Uhodl jsem!")
    else:
        print("Neplatná odpověď. Zadej 'v', 'm' nebo 's'.")
print()

print("Uhodl jsem tvoje číslo na", pokusy, "pokusů.")
print()
print("=============================================================")