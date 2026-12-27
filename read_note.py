import csv

# variable that hold question and answers for anki
cards = [
    ("Qu'est-ce que la mémoire de travail",
    "Un système qui maintient et manipule temporairement l'information")
]

with open("cards.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(cards)