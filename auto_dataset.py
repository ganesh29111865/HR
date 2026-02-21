from docx import Document
import os, random

os.makedirs("dataset/biased", exist_ok=True)
os.makedirs("dataset/neutral", exist_ok=True)

biased = [
"young aggressive salesman","male candidates preferred","female receptionist under 25",
"strong man required","boys for night shift work","male engineers only",
"young energetic male staff","female assistant preferred","manpower for heavy work"
]

neutral = [
"motivated sales professional","all qualified candidates welcome",
"front office executive","warehouse associate","customer service representative",
"inclusive hiring policy","equal opportunity employer","operations staff required"
]

templates = [
"We are hiring a {}.",
"Our company is seeking a {}.",
"Immediate requirement for {}.",
"Applications invited for {}.",
"Looking for a {} to join our team."
]

def create(folder, words):
    for i in range(1000):
        doc = Document()
        doc.add_paragraph(random.choice(templates).format(random.choice(words)))
        doc.save(f"dataset/{folder}/{folder}_{i}.docx")

create("biased", biased)
create("neutral", neutral)

print("Dataset created successfully!")