import pandas as pd
from processor import clean_text

def scrape_tweets():
    df = pd.read_csv("../data/sample_tweets.csv")
    df['clean_text'] = df['content'].apply(clean_text)
    df.to_csv("../data/cleaned_tweets.csv", index=False)
    print("✅ Tweets scraped and cleaned -> data/cleaned_tweets.csv")

if __name__ == "__main__":
    scrape_tweets()
