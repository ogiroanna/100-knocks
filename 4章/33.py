for token in doc:
    if token.head != token:
        print(f"{token.text}\t{token.head.text}")
