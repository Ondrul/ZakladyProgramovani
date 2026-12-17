def pridej_polozku(seznam, polozka):
    seznam.append(polozka)


def vypis_seznam(seznam):
    for polozka in seznam:
        print(polozka)


nakup = []
pridej_polozku(nakup, "chleba")
pridej_polozku(nakup, "mleko")
vypis_seznam(nakup)
