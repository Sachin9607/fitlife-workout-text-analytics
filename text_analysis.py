# Importing required libraries for text analysis
import os
import pandas as pd
import numpy as np
import re
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud

from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
from sklearn.decomposition import LatentDirichletAllocation

# Reading all text files from current directory
texts = {}
for file in os.listdir("."):
    if file.endswith(".txt"):
        with open(file, encoding="utf-8", errors="ignore") as f:
            texts[file.replace(".txt", "")] = f.read()

print(f"Loaded {len(texts)} documents.")

# Defining stopwords manually
stop_words = {
    "the","and","to","of","a","in","that","is","it","was","for","on","as","with",
    "his","her","at","by","an","be","this","which","or","from","but","not","are",
    "have","had","they","you","were","their","one","all","we","can","has","there"
}

# Cleaning and tokenising text
def cleaning_and_tokenising(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    tokens = text.split()
    tokens = [t for t in tokens if t not in stop_words and len(t) > 2]
    return tokens

# Processing documents
tokenised_texts = {}
document_stats = []

for title, content in texts.items():
    tokens = cleaning_and_tokenising(content)
    tokenised_texts[title] = tokens

    document_stats.append({
        "Document": title,
        "Total_Words": len(content.split()),
        "Clean_Tokens": len(tokens),
        "Unique_Tokens": len(set(tokens)),
        "Lexical_Diversity": round(len(set(tokens)) / len(tokens), 4)
    })

df_stats = pd.DataFrame(document_stats)
df_stats
