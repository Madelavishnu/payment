import joblib
import re

# Dummy ML Model (Mocked)
def is_fake_url(url: str):
    fake_keywords = ["fraud", "scam", "clickhere", "free", "lottery", "win"]
    for word in fake_keywords:
        if word in url.lower():
            return True
    return False
