print("********************************************************************")
print()

def ctverec(a):
    for i in range(a):
        print("*" * a)

def obdelnik(a, b):
    for i in range(b):
        print("*" * a)

def obdelnik_nevyplneny(a, b):
    print("*" * a)

    for i in range(b - 2):
        print("*" + " " * (a - 2) + "*")

    if b > 1:
        print("*" * a)


def trojuhelnik_pravouhly(a):
    for i in range(1, a + 1):
        print("*" * i)

def trojuhelnik_rovnoramenny(a):
    for i in range(1, a + 1):
        mezery = a - i
        hvezdicky = 2 * i - 1
        print(" " * mezery + "*" * hvezdicky)


print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

pokracovat = "ano"

while pokracovat == "ano":

    obrazec = input("\nJaký obrazec chceš vykreslit? ")

    if obrazec == "c":
        a = int(input("Jak velká má být jeho strana? "))
        ctverec(a)

    elif obrazec == "o":
        a = int(input("Jaká má být délka strany a? "))
        b = int(input("Jaká má být délka strany b? "))
        obdelnik(a, b)

    elif obrazec == "on":
        a = int(input("Jaká má být délka strany a? "))
        b = int(input("Jaká má být délka strany b? "))
        obdelnik_nevyplneny(a, b)

    elif obrazec == "tp":
        a = int(input("Jak vysoký má být? "))
        trojuhelnik_pravouhly(a)

    elif obrazec == "tr":
        a = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_rovnoramenny(a)

    else:
        print("Neznámý obrazec!")

    pokracovat = input("\nChceš vykreslit další obrazec? ").lower()


print("Děkuji za použití programu.")
print("********************************************************************")