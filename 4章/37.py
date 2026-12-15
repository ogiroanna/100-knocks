import collections
import gc
import gzip
import json
import os
import re
import spacy

TAB = chr(9)
NL = chr(10)

for _var in ("nlp", "counter", "batch_chunks", "doc", "article", "plain"):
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


nlp = spacy.load("ja_ginza", disable=["parser", "ner"])
noun_counter = collections.Counter()
chunk_size = 40000

input_file = "jawiki-country.json.gz"
output_dir = "output"
output_file = os.path.join(output_dir, "output37.txt")
os.makedirs(output_dir, exist_ok=True)


def iter_chunks(text: str, max_bytes: int = 40000):
  text_bytes = text.encode("utf-8")
  for i in range(0, len(text_bytes), max_bytes):
    chunk = text_bytes[i : i + max_bytes].decode("utf-8", errors="ignore")
    if chunk.strip():
      yield chunk


batch_chunks = []
article_count = 0

with gzip.open(input_file, "rt", encoding="utf-8") as f:
  for line in f:
    article_count += 1
    article = json.loads(line)
    plain = remove_markup(article.get("text", ""))
    batch_chunks.extend(iter_chunks(plain, chunk_size))

    if article_count % 15 == 0:
      for doc in nlp.pipe(batch_chunks, batch_size=8):
        noun_counter.update(
            [token.lemma_ for token in doc if token.pos_ == "NOUN"]
        )
      batch_chunks.clear()
      gc.collect()
      print(f"処理済み記事数: {article_count}")

if batch_chunks:
  for doc in nlp.pipe(batch_chunks, batch_size=8):
    noun_counter.update([token.lemma_ for token in doc if token.pos_ == "NOUN"])
  batch_chunks.clear()
  gc.collect()

with open(output_file, "w", encoding="utf-8") as out_f:
  for word, count in noun_counter.most_common(20):
    line_str = f"{word}{TAB}{count}"
    out_f.write(line_str + NL)
    print(line_str)
