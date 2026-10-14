
print("dobrý den")
print()

pocet = int(input("Zadej počet lidí: "))
cena_vztupenka = 500

typ_slevy = "bez slevy"

cena_vztupenka = cena_vztupenka * pocet
if pocet >=4:
    cena_vztupenka = cena_vztupenka * pocet * 0.75
    typ_slevy = "skupinová sleva"
else:
    vek = float(input("Zadej věk: "))
    if vek >= 65:
        cena_celkova = cena_vztupenka * pocet * 0.8
        typ_slevy = "seniorská sleva"
    elif vek<26:
        student = input("Jste student? [ano/ne] ")
        if student == "ano":
            cena_celkova = cena_vztupenka * pocet * 0.70
            typ_slevy = "studentská sleva"
print(f"Cena 1 osoba: {cena_celkova / pocet} Kč")
print(f"Celková cena: {cena_celkova} Kč")
print(typ_slevy)