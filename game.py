
import json

with open('games.json', 'r', encoding='utf-8') as f:
    games = json.load(f)

pred = 0

for game in games:
    if game["completed"]:
        pred += 1

for game in games:
    if game["title"] == "Hades":
        game["completed"] = True

po = 0

for game in games:
    if game["completed"]:
        po += 1

with open('games_updated.json', 'w', encoding='utf-8') as f:
    json.dump(games, f, indent=2)

print("dokoncene hry pred:", pred)
print("dokoncene hry po:", po)


#for game in loaded:
#    if game["completed"]:
#        print(game["title"])
