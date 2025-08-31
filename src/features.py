import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

def extract_features():
    df = pd.read_csv("../data/cleaned_tweets.csv")
    vectorizer = CountVectorizer(max_features=20)
    X = vectorizer.fit_transform(df['clean_text'])
    features = pd.DataFrame(X.toarray(), columns=vectorizer.get_feature_names_out())
    features['hashtag_count'] = df['content'].str.count("#")
    features['mention_count'] = df['content'].str.count("@")
    features.to_csv("../data/features.csv", index=False)
    print("✅ Features extracted -> data/features.csv")

if __name__ == "__main__":
    extract_features()
