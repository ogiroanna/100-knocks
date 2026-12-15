from collections import Counter
import gc
import gzip
import json
import re
import matplotlib.pyplot as plt
import spacy

# 前のセルの残存オブジェクトがあれば解放してRAMを確保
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
word_counter = Counter()
batch_chunks = []
article_count = 0

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
  for line in f:
    article_count += 1
    article = json.loads(line)
    plain = remove_markup(article.get("text", ""))
    batch_chunks.extend(iter_chunks(plain, max_bytes=40000))

    if article_count % 20 == 0:
      for doc in nlp.pipe(batch_chunks, batch_size=16):
        word_counter.update([token.lemma_ for token in doc])
      batch_chunks.clear()
      gc.collect()
      print(f"処理済み記事数: {article_count}")

if batch_chunks:
  for doc in nlp.pipe(batch_chunks, batch_size=16):
    word_counter.update([token.lemma_ for token in doc])
  batch_chunks.clear()
  gc.collect()

freqs = [count for _, count in word_counter.most_common()]
ranks = list(range(1, len(freqs) + 1))

plt.figure(figsize=(8, 5))
plt.plot(ranks, freqs)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Rank (log scale)")
plt.ylabel("Frequency (log scale)")
plt.title("Zipf's Law")
plt.grid(True, which="both", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()
