import pandas as pd
import pickle

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training Dataset
data = {
    "Skills": [
        "Python SQL Machine Learning",
        "Python SQL Power BI",
        "HTML CSS JavaScript",
        "Java SQL Spring Boot",
        "Python Machine Learning Deep Learning",
        "Python Django SQL",
        "Excel SQL Power BI",
        "HTML CSS JavaScript React"
    ],
    "Career": [
        "Data Scientist",
        "Data Analyst",
        "Web Developer",
        "Java Developer",
        "ML Engineer",
        "Python Developer",
        "Business Analyst",
        "Frontend Developer"
    ]
}

# Create Dataset
df = pd.DataFrame(data)

# Convert Skills into Numerical Features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["Skills"])

# Train Model
model = MultinomialNB()
model.fit(X, df["Career"])

# Save Model
with open("career_model.pkl", "wb") as file:
    pickle.dump(model, file)

# Save Vectorizer
with open("vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)

print("Career Prediction Model Trained Successfully!")