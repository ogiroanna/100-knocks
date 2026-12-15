sent_doc = nlp("メロスは激怒した。")
for token in sent_doc:
    print(f"{token.text} [{token.dep_}] --> {token.head.text}")
