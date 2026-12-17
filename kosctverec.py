pocet = 0
pocet = int(input())
while pocet <= 0 or pocet %2 == 0:
    print("Zadej platne cislo:")
    pocet = int(input())
    
for i in range(pocet + 1):
    print(i)

