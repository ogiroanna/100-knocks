from collections import Counter, defaultdict
import gc
import gzip
import json
import math
import re
import spacy

TAB = chr(9)
NL = chr(10)

for _var in ("nlp", "counter", "noun_counter", "batch_chunks", "doc"):
  if _var in globals():
    del globals()[_var]
gc.collect()


def remove_markup(text: str) -> str:
  text = re.sub("'''''", "", text)
  text = re.sub("'''", "", text)
  text = re.sub("''", "", text)
  text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", text)
  text = re.sub(r"\{\{(?:[^|\}]*\|)?([^\}]+)\}\}", r"\1", text)
  text = re.sub(r"<ref.*?/>", "", text)
  text = re.sub(r"<ref.*?>.*?</ref>", "", text)
  text = re.sub(r"<br\s*/?>", "", text)
  return text


def iter_chunks(text: str, max_bytes: int = 40000):
  text_bytes = text.encode("utf-8")
  for i in range(0, len(text_bytes), max_bytes):
    chunk = text_bytes[i : i + max_bytes].decode("utf-8", errors="ignore")
    if chunk.strip():
      yield chunk


nlp = spacy.load("ja_ginza", disable=["parser", "ner"])

japan_nouns = Counter()
df = Counter()
num_docs = 0

pending_articles = []

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
  for line in f:
    article = json.loads(line)
    title = article.get("title", "")
    plain_text = remove_markup(article.get("text", ""))
    chunks = list(iter_chunks(plain_text, max_bytes=40000))
    pending_articles.append((title, chunks))
    num_docs += 1

    if len(pending_articles) == 20:
      flat_chunks = [c for _, cs in pending_articles for c in cs]
      docs_iter = nlp.pipe(flat_chunks, batch_size=8)

      for art_title, cs in pending_articles:
        art_nouns = []
        for _ in cs:
          doc = next(docs_iter)
          art_nouns.extend([t.lemma_ for t in doc if t.pos_ == "NOUN"])
        for n in set(art_nouns):
          df[n] += 1
        if art_title == "日本":
          japan_nouns.update(art_nouns)

      pending_articles.clear()
      gc.collect()
      print(f"処理済み記事数: {num_docs}")

if pending_articles:
  flat_chunks = [c for _, cs in pending_articles for c in cs]
  docs_iter = nlp.pipe(flat_chunks, batch_size=8)
  for art_title, cs in pending_articles:
    art_nouns = []
    for _ in cs:
      doc = next(docs_iter)
      art_nouns.extend([t.lemma_ for t in doc if t.pos_ == "NOUN"])
    for n in set(art_nouns):
      df[n] += 1
    if art_title == "日本":
      japan_nouns.update(art_nouns)
  pending_articles.clear()
  gc.collect()

tfidf_scores = []
for term, tf in japan_nouns.items():
  if df[term] > 0 and num_docs > 0:
    idf = math.log(num_docs / df[term])
    tfidf_scores.append((term, tf, idf, tf * idf))

tfidf_scores.sort(key=lambda x: x[3], reverse=True)
for term, tf, idf, score in tfidf_scores[:20]:
  print(f"{term}{TAB}TF={tf}{TAB}IDF={idf:.4f}{TAB}TF*IDF={score:.4f}")
