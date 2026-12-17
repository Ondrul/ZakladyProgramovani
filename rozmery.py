diameters = [25.01, 24.97, 25.06, 25.00, 24.94, 25.03, 25.05, 24.95, 25.10, 24.99]
poradi = 1
zmetci = 0
for i in diameters:
    if i > 25.05 or i < 24.95:
        print(f"{poradi}:{i}mm ŠPATNÝ ")
        zmetci=zmetci + 1 
    else:
        print(f"{poradi}:{i}mm OK ")
    poradi = poradi + 1

print(f"Pocet zmetku:{zmetci}")


