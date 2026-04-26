import re

def extract_skills(text):
    """Extract skills from text by splitting by commas or newlines."""
    # If the user typed comma-separated skills
    if ',' in text:
        skills = [s.strip().lower() for s in text.split(',')]
    else:
        # If it's a paragraph, we'll just extract words as basic skills (fallback)
        words = re.findall(r'\b[a-zA-Z0-9+#.-]{2,}\b', text.lower())
        # Filter out common stop words to keep mostly nouns/skills
        stopwords = {'the', 'and', 'for', 'with', 'you', 'will', 'this', 'that', 'are', 'your', 'have', 'from', 'but', 'not'}
        skills = list(set([w for w in words if w not in stopwords]))
        
    return [s for s in skills if s]

def match_candidate_to_jd(jd_text, resume_text):
    # Deterministic matching logic without LLM
    jd_skills = extract_skills(jd_text)
    
    if not jd_skills:
        return {
            "score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "status": "Rejected"
        }
        
    resume_text_lower = resume_text.lower()
    
    matched_skills = []
    missing_skills = []
    
    for skill in jd_skills:
        # Simple string match. For better accuracy, we look for word boundaries.
        if re.search(r'\b' + re.escape(skill) + r'\b', resume_text_lower):
            matched_skills.append(skill.title())
        else:
            missing_skills.append(skill.title())
            
    match_score = (len(matched_skills) / len(jd_skills)) * 100
    match_score = round(match_score, 1)
    
    status = "Shortlisted 🎉" if match_score >= 70 else "Rejected"
    
    return {
        "score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "status": status
    }
