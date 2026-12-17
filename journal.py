
from datetime import datetime

def add(path, text):
    try:
        with open(path, "a", encoding="utf-8") as file:
            cas = datetime.now().strftime("%Y-%m-%d %H:%M")
            file.write(cas + text + "\n")

    except FileNotFoundError:
           print("Soubor nebyl nalezen")

def list(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
             for i in file:
                  print(i)
    
    except FileNotFoundError:
            print("Soubor nebyl nalezen")

def search(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
                pass
         
    except FileNotFoundError:
                 print("Soubor nebyl nalezen")

add("journal.txt", "Ahoj")
list("journal.txt")
        