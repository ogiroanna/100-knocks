# トークン単位で「名詞 + の + 名詞」を抽出する例
no_phrases = []
for i in range(len(doc) - 2):
    t1, t2, t3 = doc[i], doc[i + 1], doc[i + 2]
    if t1.pos_ == "NOUN" and t2.text == "の" and t3.pos_ == "NOUN":
        no_phrases.append(f"{t1.text}{t2.text}{t3.text}")

print("32. AのB:", no_phrases)
