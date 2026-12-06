from docx import Document 

doc = Document("./cover_letters/le_van_c.docx")

folder = "cover_letters/le_van_c.docx"
file_name = ""

text = ""

for paragraph in doc.paragraphs: 
    text += paragraph.text + "\n"

print(text)