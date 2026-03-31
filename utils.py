def analyze_resume(resume, jd):
    resume_words = set(resume.lower().split())
    jd_words = set(jd.lower().split())

    matched = resume_words.intersection(jd_words)
    score = int((len(matched) / len(jd_words)) * 100) if jd_words else 0

    missing = jd_words - resume_words

    return score, list(missing)[:10]