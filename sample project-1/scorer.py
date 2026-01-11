def calculate_match_score(resume_skills, jd_skills):
    """
    Calculates a score (0-100) based on the percentage of JD skills 
    present in the resume.
    """
    if not jd_skills:
        return 0
    
    resume_set = set([s.lower() for s in resume_skills])
    jd_set = set([s.lower() for s in jd_skills])
    
    matched_count = len(jd_set.intersection(resume_set))
    total_jd_skills = len(jd_set)
    
    score = (matched_count / total_jd_skills) * 100
    return round(score, 2)
