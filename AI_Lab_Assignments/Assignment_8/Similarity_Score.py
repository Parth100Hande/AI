# Similarity Score using TF-IDF

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sentence1 = input("Enter Sentence 1: ")
sentence2 = input("Enter Sentence 2: ")

documents = [sentence1, sentence2]

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)

# Cosine Similarity
similarity = cosine_similarity(tfidf_matrix[0:1],
                               tfidf_matrix[1:2])

score = similarity[0][0]

print("\nSimilarity Score:", round(score, 4))

# Labeling
if score >= 0.80:
    label = "Very High"

elif score >= 0.60:
    label = "High"

elif score >= 0.40:
    label = "Moderate"

elif score >= 0.20:
    label = "Low"

else:
    label = "Very Low"

print("Similarity Label:", label)