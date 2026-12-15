import spacy

nlp = spacy.load("ja_ginza")  # または MeCab / SudachiPy などに読み替え
doc = nlp(text)

# 31. 動詞と原型
verb_lemmas = [(token.text, token.lemma_) for token in doc if token.pos_ == "VERB"]
print("31. (動詞, 原型):", verb_lemmas)
