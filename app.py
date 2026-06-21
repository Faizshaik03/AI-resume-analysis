from flask import Flask,render_template,request
import os
import PyPDF2
from skills import extract_skills,match_skills
app=Flask(__name__)
UPLOAD_FLODER="uploads"
if not os.path.exists(UPLOAD_FLODER):
    os.makedirs(UPLOAD_FLODER)
app.config['UPLOAD_FLODER']=UPLOAD_FLODER
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/analyze",methods=['POST'])
def analyze():
    file=request.files['resume']
    job_role=request.form['job_role']
    filepath=os.path.join(app.config['UPLOAD_FLODER'],file.filename)
    file.save(filepath)
    text=extract_text_from_pdf(filepath)
    extracted_skills=extract_skills(text)
    match_percent,missing_skills=match_skills(extracted_skills,job_role)
    return render_template("result.html",skills=extracted_skills,match=match_percent,missing=missing_skills)
def extract_text_from_pdf(pdf_path):
    text=""
    with open(pdf_path,'rb') as file:
        reader=PyPDF2.PdfReader(file)
        for page in reader.pages:
            text+=page.extract_text()
    return text
if __name__=="__main__":
    app.run(debug=True)