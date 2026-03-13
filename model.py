
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("dataset.csv")
data["content"] = data["title"] + " " + data["description"]

vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(data["content"])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def recommend(title):
    title = title.lower()
    indices = pd.Series(data.index, index=data["title"].str.lower())

    if title not in indices:
        return ["No recommendations found."]

    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:6]

    content_indices = [i[0] for i in sim_scores]
    return data["title"].iloc[content_indices].tolist()
