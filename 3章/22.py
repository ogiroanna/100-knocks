import re

for line in uk_text.splitlines():
  m = re.search(r"\[\[Category:([^\]|]+)(?:\|.*)?\]\]", line)
  if m:
    category_name = m.group(1)
    print(category_name)
