import pandas as pd
import matplotlib.pyplot as plt

def generate_signals():
    df = pd.read_csv("../data/features.csv")
    df['signal'] = df['hashtag_count'].apply(lambda x: "BUY" if x > 1 else "SELL" if x == 0 else "NEUTRAL")
    df.to_csv("../data/signals.csv", index=False)
    counts = df['signal'].value_counts()
    counts.plot(kind='bar', title='Trading Signals')
    plt.savefig("../reports/sample_chart.png")
    print("✅ Signals generated -> data/signals.csv")
    print("📊 Chart saved -> reports/sample_chart.png")

if __name__ == "__main__":
    generate_signals()
