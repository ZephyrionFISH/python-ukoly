x1_oblast = 4
y1_oblast = 2
x2_oblast = 9
y2_oblast = 7

xb = int(input("Zadej x souřadnici bodu: "))
yb = int(input("Zadej y souřadnici bodu: "))

lezi_na_1 = xb == x1_oblast and xb >= x2_oblast and yb <= y1_oblast
lezi_na_2 = xb == y1_oblast and yb >= y2_oblast and xb <= x2_oblast
lezi_na_3 = xb >= x1_oblast and xb <= x2_oblast and yb == y2_oblast
lezi_na_4 = xb >= y1_oblast and xb <= y2_oblast and xb == x1_oblast

if xb >= x1_oblast and xb <= x2_oblast and yb >= y1_oblast and yb <= y2_oblast:
    print("Bod se nachází uvnitř oblasti")
elif lezi_na_1 or lezi_na_2 or lezi_na_3 or lezi_na_4:
    print("Bod se nachází na hranici oblasti")

else:
    print("Bod se nachází mimo oblast")