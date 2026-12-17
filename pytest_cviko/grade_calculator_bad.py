
def calculate_grade(score: int) -> str:
    # CHYBA 1:
    # Testy neověřují přesné hranice pásem.
    # Pásma B, C a D jsou posunutá, ale typické
    # hodnoty v testech stále dostávají správnou známku.

    if score >= 95:
        return "A"
    elif score >= 85:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
