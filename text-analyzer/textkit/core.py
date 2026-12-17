def normalize_whitespace(text: str) -> str:
    """Rozdělí text na slova a spojí je jednou mezerou."""
    slova = text.split()
    return " ".join(slova)


def count_words(text: str) -> int:
    """Vrátí počet slov oddělených bílými znaky."""
    slova = text.split()
    return len(slova)
