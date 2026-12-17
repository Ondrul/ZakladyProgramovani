
def text_statistics(path):
    pocet = 0
    neprazdne = 0
    slova = 0
    znaky_celkem = 0
    znaky_max = 0

    try:
        with open(path, "r", encoding="utf-8") as soubor:
            for i in soubor:
                pocet += 1

                znaky = len(i.rstrip("\r\n"))
                znaky_celkem += znaky

                if znaky > znaky_max:
                    znaky_max = znaky

                if i.strip():
                    neprazdne += 1

                slova += len(i.split())

        print("Celkový počet znaků:", znaky_celkem)
        print("Nejdelší řádek má znaků:", znaky_max)
        print("Celkový počet řádků:", pocet)
        print("Neprázdných řádků:", neprazdne)
        print("Celkový počet slov:", slova)

    except FileNotFoundError:
        print("Soubor nebyl nalezen")

text_statistics("zkouska.txt")
