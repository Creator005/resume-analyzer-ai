def get_matched_skills(resume_skills, jd_skills):
    """Returns a set of skills that appear in both the resume and the JD."""
    resume_set = set([s.lower() for s in resume_skills])
    jd_set = set([s.lower() for s in jd_skills])
    
    matches = resume_set.intersection(jd_set)
    # Return formatted matches based on original casing from JD if possible, 
    # but here we'll just title case them for consistency.
    return [skill.title() for skill in matches]

def get_missing_skills(resume_skills, jd_skills):
    """Returns a set of skills present in the JD but missing from the resume."""
    resume_set = set([s.lower() for s in resume_skills])
    jd_set = set([s.lower() for s in jd_skills])
    
    missing = jd_set - resume_set
    return [skill.title() for skill in missing]
