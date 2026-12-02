def cislo_na_text(hodnota):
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
    else:
        return "?"

def fromDEC(cislo, zaklad):
    prevedene_cislo = ""
    while cislo>0:
        zbytek = cislo % zaklad
        prevedene_cislo = prevedene_cislo + cislo_na_text(zbytek)
        cislo //= zaklad

    return prevedene_cislo

print(fromDEC(255, 16))