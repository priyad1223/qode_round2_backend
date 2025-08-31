import re

def clean_text(text):
    text = re.sub(r"http\S+", "", text)  # remove URLs
    text = re.sub(r"@[A-Za-z0-9_]+", "", text)  # remove mentions
    text = re.sub(r"#[A-Za-z0-9_]+", "", text)  # remove hashtags
    text = re.sub(r"[^A-Za-z0-9 ]+", "", text)  # remove special chars
    return text.strip().lower()
