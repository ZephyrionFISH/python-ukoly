print("=============================================================")
import random

tajne_cislo = random.randint(1, 20)

tip = 0
pokusy = 0
max_pokusu = 5

print("Zkus hádat tajné číslo!")
print()
print("Vyberu si číslo od 1 do 20.")
print()
print("Máš 5 pokusů.")
print()
while tip != tajne_cislo and pokusy < max_pokusu:

    tip = int(input("Zadej svůj tip: "))

    if tip < 1 or tip > 20:
        print("Zadal jsi číslo mimo rozsah (1–20)!")
        continue

    pokusy += 1

    if tip < tajne_cislo:
        print("Moje číslo je VĚTŠÍ!")

    elif tip > tajne_cislo:
        print("Moje číslo je MENŠÍ!")

    else:
        print("Správně!")

if tip == tajne_cislo:
    print(f"Gratuluji! Uhodl jsi číslo {tajne_cislo} na {pokusy}. pokus.")
else:
    print(f"Bohužel ti došly pokusy! Tajné číslo bylo {tajne_cislo}.")
print()
print("=============================================================")