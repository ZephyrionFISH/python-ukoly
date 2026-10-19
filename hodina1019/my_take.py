print("===========================================================")
print()
print("Napište náhodné 3 čísla")
print()
cislo1 = float(input("Zadejte první číslo: "))
print()
cislo2 = float(input("Zadejte druhé číslo: "))
print()
cislo3 = float(input("Zadejte třetí číslo: "))
print()
print(f"Zadaná čísla jsou: {cislo1}, {cislo2}, {cislo3}")

if cislo1 > cislo2 and cislo1 > cislo3:
    print(f"Max : {cislo1}")  
elif cislo2 > cislo1 and cislo2 > cislo3:
    print(f"Max : {cislo2}")
elif cislo3 > cislo1 and cislo3 > cislo2:
    print(f"Max : {cislo3}")
elif cislo1 == cislo2 and cislo1 > cislo3:
    print(f"Max : {cislo1}")
elif cislo1 == cislo3 and cislo1 > cislo2:
    print(f"Max : {cislo1}")
elif cislo2 == cislo3 and cislo2 > cislo1:
    print(f"Max : {cislo2}")
elif cislo1 == cislo2 and cislo1 == cislo3:
    print(f"")
elif cislo1 < cislo2 and cislo1 < cislo3:
    print(f"Min : {cislo1}")
elif cislo2 < cislo1 and cislo2 < cislo3:
    print(f"Min : {cislo2}")
elif cislo3 < cislo1 and cislo3 < cislo2:
    print(f"Min : {cislo3}")
print()
if cislo1 == cislo2 == cislo3:
    print(f"Všechna čísla mají stejou hodnotu : {cislo1}")
else:
    print(f"Min : {min(cislo1, cislo2, cislo3)}")
print()
print("===========================================================")