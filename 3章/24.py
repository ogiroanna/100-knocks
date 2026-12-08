import re

for line in uk_text.splitlines():
  for m in re.finditer(r"\[\[(?:ファイル|File):([^\]|]+)", line):
    filename = m.group(1).strip()
    print(filename)
