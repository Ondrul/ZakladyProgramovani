def normalize(birth_number):
    cislo = ""
    for i in birth_number:
        for dig in i:
            try:
                num = int(dig)
                cislo += str(num)
            except ValueError:
                print(dig)
    return cislo


def is_valid(birth_number):
    delka = 0
    if int(birth_number) % 11 == 0:
        for i in birth_number:
            delka = delka + 1
        if delka == 10:
            print("is valid")
        else:
            print("isnt valid")
    else:
        print("isnt valid")
    



cislonarozeni = "0611132027"
cislo = normalize(cislonarozeni)
print(cislo)
is_valid(cislo)
