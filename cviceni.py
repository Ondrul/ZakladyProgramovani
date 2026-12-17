cislo = int(input())
kontrola = int(cislo)
binarka = ""
print(f"Cislo:{cislo}")
while cislo > 0:
    if cislo % 2 == 0:
        cislo = cislo // 2
        binarka = binarka + "0"
    else:
        cislo = cislo // 2
        binarka = binarka + "1"


print(f"Binarne: {binarka[::-1]}")

print(f"kontrola: {bin(kontrola)} ")