import pdfplumber
import re
import json

def extract_text_from_pdf(file_path):
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except Exception as e:
        print("Error reading PDF:", e)
    return text


def clean_text(text):
    text = text.lower()
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'[^a-z0-9+#.\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text


SYNONYM_MAP = {
    "sklearn": "scikit-learn",
    "powerbi": "power bi",
    "ml": "machine learning",
    "dl": "deep learning"
}


def normalize_synonyms(text):
    for short, full in SYNONYM_MAP.items():
        pattern = r'\b' + re.escape(short) + r'\b'
        text = re.sub(pattern, full, text)
    return text


def load_skills(json_path):
    with open(json_path, 'r') as file:
        skills = json.load(file)
    return skills


def extract_skills(text, skills_dict):
    extracted_skills = {}

    for category, skills in skills_dict.items():
        found = []
        for skill in skills:
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text):
                found.append(skill)
        if found:
            extracted_skills[category] = list(set(found))

    return extracted_skills


if __name__ == "__main__":
    pdf_path = "sample_resume.pdf"
    skills_json_path = "skills.json"

    raw_text = extract_text_from_pdf(pdf_path)
    cleaned_text = clean_text(raw_text)
    normalized_text = normalize_synonyms(cleaned_text)

    skills_dict = load_skills(skills_json_path)
    extracted = extract_skills(normalized_text, skills_dict)

    print("Extracted Skills:")
    for category, skills in extracted.items():
        print(f"    {category}: {', '.join(skills)}")
    print("\n")