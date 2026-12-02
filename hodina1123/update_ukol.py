
def ctverec(n):
    if n <= 0:
        return None

    radek = 1
    while radek <= n:
        print("*" * n)
        radek += 1



def obdelnik(a, b):
    if a <= 0 or b <= 0:
        return None

    radek = 1
    while radek <= b:
        print("*" * a)
        radek += 1



def ctverec_nevyplneny(n):
    if n <= 0:
        return None

    radek = 1
    while radek <= n:
        if radek == 1 or radek == n:
            print("*" * n)
        else:
            print("*" + " " * (n - 2) + "*")
        radek += 1



def obdelnik_nevyplneny(a, b):
    if a <= 0 or b <= 0:
        return None

    radek = 1
    while radek <= b:
        if radek == 1 or radek == b:
            print("*" * a)
        else:
            print("*" + " " * (a - 2) + "*")
        radek += 1



def trojuhelnik_levy(n):
    if n <= 0:
        return None

    radek = 1
    while radek <= n:
        print("*" * radek)
        radek += 1


def trojuhelnik_pravy(n):
    if n <= 0:
        return None

    radek = 1
    while radek <= n:
        mezery = n - radek
        print(" " * mezery + "*" * radek)
        radek += 1

def trojuhelnik_rovnoramenny(n):
    if n <= 0:
        return None

    radek = 1

    if n % 2 == 0:
        vyska = n // 2
    else:
        vyska = (n + 1) // 2

    while radek <= vyska:
        hvezdicky = n - 2 * (vyska - radek)
        mezery = (n - hvezdicky) // 2

        print(" " * mezery + "*" * hvezdicky)
        radek += 1



print("********************************************************************")
print()
print("Vítej v programu pro kreslení geometrických tvarů!")

pokracovat = "ano"

while pokracovat == "ano":

    obrazec = input("\nJaký obrazec chceš vykreslit? ").lower()

    if obrazec == "c":
        velikost = int(input("Jak velká má být jeho strana? "))
        ctverec(velikost)

    elif obrazec == "o":
        a = int(input("Jaká má být délka strany a? "))
        b = int(input("Jaká má být délka strany b? "))
        obdelnik(a, b)

    elif obrazec == "cn":
        velikost = int(input("Jak velká má být jeho strana? "))
        ctverec_nevyplneny(velikost)

    elif obrazec == "on":
        a = int(input("Jaká má být délka strany a? "))
        b = int(input("Jaká má být délka strany b? "))
        obdelnik_nevyplneny(a, b)

    elif obrazec == "tpl":
        velikost = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_levy(velikost)

    elif obrazec == "tpp":
        velikost = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_pravy(velikost)

    elif obrazec == "tr":
        velikost = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_rovnoramenny(velikost)

    else:
        print("Neznámý obrazec!")

    pokracovat = input("\nChceš vykreslit další obrazec? ").lower()


print("Děkuji za použití programu.")
print()
print("********************************************************************")