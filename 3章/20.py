import gzip
import json


def load_uk_text(path="jawiki-country.json.gz"):
  with gzip.open(path, "rt", encoding="utf-8") as f:
    for line in f:
      article = json.loads(line)
      if article["title"] == "イギリス":
        return article["text"]
  return ""


uk_text = load_uk_text()
print(uk_text)
