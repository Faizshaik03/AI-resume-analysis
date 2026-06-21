import spacy
nlp=spacy.load("en_core_web_sm")
skills_db=["python","flask","django","mysql","mongodb","html","css","javascript","java","c++","machine learning","sql"]
job_skills={
    "python developer":["python","flask","mysql","html","css"],
    "data scientist":["python","machine learning","sql"]
}
def extract_skills(text):
    text=text.lower()
    found_skills=[]
    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)
    return found_skills
def match_skills(user_skills,job_role):
    required_skills=job_skills.get(job_role.lower(),[])
    matched=set(user_skills).intersection(required_skills)
    missing=set(required_skills)-set(user_skills)
    if len(required_skills)==0:
        return 0,[]
    match_percent=int((len(matched)/len(required_skills))*100)
    return match_percent,list(missing)