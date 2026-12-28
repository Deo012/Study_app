import csv
from Document_class import Document;
import ollama;

# variable that hold question and answers for anki
cards = [
    ("Qu'est-ce que la mémoire de travail",
    "Un système qui maintient et manipule temporairement l'information")
]

with open("cards.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(cards)

# Choose a class material
class_notes : Document = Document();
class_notes.load("/home/deogr/Documents/Gabriel_Roy_college/Soins_Infirmiers/2_Session_automne2026/Communication_psychologie/Semaine_14_et_15/Notes_Cours_14_Adolescence_et_Age_Adulte.docx");

# connect to docker container running on localhost:11434
client = ollama.Client(host='http://localhost:11434')
response = client.chat(
    model='gpt-oss:20b ',  
    messages=[
        {'role': 'system', 'content': 'Understand the material and make a question answer like questionnaire.'},
        {'role': 'user', 'content': class_notes.text}
    ]
)
print(response['message']['content'])