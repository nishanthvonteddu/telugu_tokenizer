import re

def clean_telugu(text: str) -> str:
    text = text.replace("\r", "\n").replace("\t", " ")
    text = re.sub(r"[\u200b\u200c\u200d\u2060ɪɑː]", "", text)
    text = re.sub(r"[^A-Za-z0-9\u0C00-\u0C7F\s.,!?;:\"'()\-–—]", "", text)
    text = re.sub(r" +", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()