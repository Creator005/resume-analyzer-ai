import spacy
import pandas as pd
from spacy.matcher import PhraseMatcher
import os

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

class SkillExtractor:
    def __init__(self, skills_csv_path):
        self.skills_df = pd.read_csv(skills_csv_path)
        self.skills_list = self.skills_df['skill'].tolist()
        self.matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
        
        # Create patterns from the skills list
        patterns = [nlp.make_doc(skill) for skill in self.skills_list]
        self.matcher.add("SKILLS", patterns)

    def extract_skills(self, text):
        """Extracts skills from text using PhraseMatcher."""
        doc = nlp(text)
        matches = self.matcher(doc)
        
        extracted_skills = set()
        for match_id, start, end in matches:
            span = doc[start:end]
            extracted_skills.add(span.text.title())
            
        return list(extracted_skills)
