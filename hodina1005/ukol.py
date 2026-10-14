print("==================================")

print("zadejte čas v hodinách")
print()
cas = int(input("Zadejte čas: "))
print()
if  cas >= 24:
    print("Zadali jste špatný čas") #nejdříve pravidlo že to nesmí být více než 24 hodin, protože pak se to nedá přiřadit k žádnému pozdravu
elif cas >= 22:
    print("Dobrou noc")
elif cas >= 18:
    print("Dobrý večer")
elif cas >= 13:
    print("Dobré odpoledne")
elif cas == 12:
    print("Dobré poledne")
elif cas >= 10:
    print("Dobré dopoledne")
elif cas >= 8:
    print("Dobré ráno")
elif cas >= 0:
    print("Dobrou noc")
else:
    print("zadejte časovou hodnotu mezi 0 a 24 hodinami")

print("==================================")