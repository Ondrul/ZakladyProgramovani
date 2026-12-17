from textkit.core import count_words, normalize_whitespace


texty = ["  Dnes je hezky. ", "", "Jedna\tdva\ntři"]

for text in texty:
    print("Upravený text:", normalize_whitespace(text))
    print("Počet slov:", count_words(text))
