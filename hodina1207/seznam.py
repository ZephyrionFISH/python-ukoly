print("*************************************************************************")
s = [2,-1,-5,3,9,-3,0]
print()
print(s)
print()
# odstanit neplatné hodnoty ze seznamu s
# s = [x for x in s if x >= 0]
def filtruj_primy_pristup(seznam):
    platne = []
    index = 0
    while index < len(seznam):
        prvek = seznam[index]
        if prvek >= 0:
            platne.append(prvek)
        index += 1
    return platne
print(s)
print()
print("*************************************************************************")
