
def no_diakr(pismeno):
    s_diakritikou = ["Á", "É", "Í", "Ó", "Ú", "Ů", "Š", "Č", "Ř", "Ž", "Ý", "Ď", "Ť", "Ň"]
    bez_diakritiky = ["A", "E", "I", "O", "U", "U", "S", "C", "R", "Z", "Y", "D", "T", "N"]
    i = 0
    while i < len(s_diakritikou):
        if s_diakritikou[i].lower() == pismeno:
            return bez_diakritiky[i]
        i += 1
    return pismeno

pismeno = "á"
print(f"pismeno {pismeno}: náhrada {no_diakr(pismeno)}")
