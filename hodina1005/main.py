
print("==================================")

cislo = float(input("Zadejte číslo: "))
absolutni_hodnota = cislo

if cislo>0:
    print("Číslo je kladné.")
else:
    if cislo<0:
        print("Číslo je zaporné")
        absolutni_hodnota = -cislo
    else:
        print("Číslo je nula.")
        

print(f"Absolutní hodnota: {cislo} je {absolutni_hodnota}")

print("==================================")