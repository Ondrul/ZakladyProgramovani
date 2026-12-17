from random import Random
from timeit import repeat


def soucet_cyklem(values):
    soucet = 0
    for cislo in values:
        soucet += cislo
    return soucet


def mocniny_cyklem(values):
    mocniny = []
    for cislo in values:
        mocniny.append(cislo ** 2)
    return mocniny


def zmer(nazev, prvni, druha):
    assert prvni() == druha()
    pocet = 100
    a = min(repeat(prvni, number=pocet, repeat=5)) / pocet
    b = min(repeat(druha, number=pocet, repeat=5)) / pocet
    uspora = abs(b - a) * 10 / 2 * 100
    print(f"{nazev}: A {a * 1000000:.2f} µs, B {b * 1000000:.2f} µs, B/A {b / a:.2f}, úspora {uspora:.4f} %")


values = list(range(10_000))
zamichane = values.copy()
Random(1).shuffle(zamichane)

zmer("a) Součet", lambda: sum(values), lambda: soucet_cyklem(values))
zmer("b) Minimum", lambda: min(values), lambda: sorted(values)[0])
zmer("c) Mocniny", lambda: mocniny_cyklem(values), lambda: [cislo ** 2 for cislo in values])
zmer("d) Hledání 5", lambda: values.count(5) > 0, lambda: 5 in values)
zmer("b) Minimum po zamíchání", lambda: min(zamichane), lambda: sorted(zamichane)[0])
zmer("d) Hledání 9999", lambda: values.count(9999) > 0, lambda: 9999 in values)
