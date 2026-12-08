import re

for line in uk_text.splitlines():
  m = re.match(r"^(={2,})\s*(.+?)\s*\1$", line)
  if m:
    level = len(m.group(1)) - 1
    section_name = m.group(2)
    print(f"レベル{level}: {section_name}")
