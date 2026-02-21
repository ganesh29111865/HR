import os, re, joblib, nltk
from docx import Document
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

nltk.download("stopwords")
nltk.download("wordnet")

stop=set(stopwords.words("english"))
lem=WordNetLemmatizer()

def clean(t):
    t=re.sub(r'[^a-z\s]','',t.lower())
    return " ".join(lem.lemmatize(w) for w in t.split() if w not in stop)

def read(p):
    return " ".join(x.text for x in Document(p).paragraphs)

texts=[]
labels=[]

for f in ["biased","neutral"]:
    for file in os.listdir("dataset/"+f):
        texts.append(clean(read("dataset/"+f+"/"+file)))
        labels.append(1 if f=="biased" else 0)

vec=TfidfVectorizer()
X=vec.fit_transform(texts)

model=LogisticRegression()
model.fit(X,labels)

joblib.dump(model,"model.pkl")
joblib.dump(vec,"vectorizer.pkl")

print("Model trained successfully!")