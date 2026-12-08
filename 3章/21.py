import re

for line in uk_text.splitlines():
  if re.search(r"\[\[Category:.*?\]\]", line):
    print(line)
