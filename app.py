from flask import Flask,render_template,request,send_file
import joblib,re,io
from docx import Document

app=Flask(__name__)

model=joblib.load("model.pkl")
vec=joblib.load("vectorizer.pkl")

bias_map={
"young":"early-career",
"male":"individual",
"female":"individual",
"aggressive":"motivated",
"salesman":"sales professional",
"manpower":"workforce"
}

def clean(t):
    return re.sub(r'[^a-z\s]','',t.lower())

def process(text):
    fixed=text
    found=[]
    for b,n in bias_map.items():
        if re.search(r'\b'+b+r'\b',fixed,re.I):
            found.append(b)
            fixed=re.sub(r'\b'+b+r'\b',n,fixed,flags=re.I)

    pred=model.predict(vec.transform([clean(text)]))[0]
    return pred,found,fixed

@app.route("/",methods=["GET","POST"])
def home():
    corrected=None
    words=[]
    result=None

    if request.method=="POST":

        if request.form.get("text"):
            result,words,corrected=process(request.form["text"])

        if request.files.get("file"):
            f=request.files["file"]
            if f.filename:
                text="\n".join(p.text for p in Document(f).paragraphs)
                result,words,corrected=process(text)

                doc=Document()
                doc.add_paragraph(corrected)
                buf=io.BytesIO()
                doc.save(buf)
                buf.seek(0)

                return send_file(buf,as_attachment=True,
                download_name="corrected.docx")

    return render_template("index.html",
                           corrected=corrected,
                           words=words,
                           result=result)

app.run(debug=True)