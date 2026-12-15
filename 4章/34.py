for token in doc:
    if token.text == "メロス" and token.dep_ in ("nsubj", "obl", "dislocated"):
        print("34. 述語候補:", token.head.text, f"(dep={token.dep_})")
