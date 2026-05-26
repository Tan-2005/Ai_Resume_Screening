import os
import re
import spacy
from PyPDF2 import PdfReader
from docx import Document

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [
    "python", "java", "c++", "sql", "machine learning",
    "deep learning", "nlp", "fastapi", "streamlit",
    "tensorflow", "pytorch", "data analysis",
    "communication", "leadership", "aws", "docker"
]


def extract_text(file_path):
    text = ""

    if file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        for page in reader.pages:
            text += page.extract_text()

    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        for para in doc.paragraphs:
            text += para.text

    return text.lower()


def extract_email(text):
    match = re.search(r"[\w\.-]+@[\w\.-]+", text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    match = re.search(r"\+?\d{10,13}", text)
    return match.group(0) if match else "Not Found"


def extract_skills(text):
    skills = []

    for skill in SKILLS_DB:
        if skill.lower() in text:
            skills.append(skill)

    return list(set(skills))


def parse_resume(file_path):
    text = extract_text(file_path)

    parsed_data = {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "text": text
    }

    return parsed_data