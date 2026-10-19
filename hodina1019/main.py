
a = int(input("Zadejte první číslo: "))
b = int(input("Zadejte druhé číslo: "))
c = int(input("Zadejte třetí číslo: "))

if a>b:
    p = a
    a = b
    b = p

if b>c:
    p = b
    b = c
    c = p

if a>b:
    p = a
    a = b
    b = p

print(f"{a}, {b}, {c}")