import ginza
import spacy

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

nlp = spacy.load("ja_ginza")  # または MeCab / SudachiPy などに読み替え
doc = nlp(text)

# 30. 動詞
verbs = [token.text for token in doc if token.pos_ == "VERB"]
print("30. 動詞:", verbs)
