import json
import re

uk_info = {}

m = re.search(r"^\{\{基礎情報.*?\n(.*?)\n\}\}$", uk_text, re.MULTILINE | re.DOTALL)
if m:
  body = m.group(1)
  matches = re.findall(
      r"^\|([^=\n]+?)\s*=\s*(.*?)(?=\n\|[^=\n]+=|\Z)",
      body,
      re.MULTILINE | re.DOTALL,
  )
  for key, val in matches:
    k = key.strip()
    v = val.strip()
    if k == "公式国名" and "<ref>" in v:
      v = v.split("<ref>")[0] + "<ref>英語以外での正式国名:<br />"
    uk_info[k] = v

print(json.dumps(uk_info, ensure_ascii=False, indent=4))
