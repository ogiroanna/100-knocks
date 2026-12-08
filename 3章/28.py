import json
import re

uk_info_28 = {}

for k, v in uk_info_27.items():
  new_v = v

  new_v = re.sub(r"<ref[^>]*>.*?</ref>", "", new_v, flags=re.DOTALL)
  new_v = re.sub(r"<ref[^>]*/\s*>", "", new_v)
  new_v = re.sub(r"<references\s*/?>", "", new_v)

  new_v = new_v.replace("{{0}}", "0")

  new_v = re.sub(r"\{\{(?:lang|仮リンク|center)\|", "", new_v)
  new_v = new_v.replace("}}", "")

  new_v = re.sub(r"<br\s*/?>", "", new_v)

  uk_info_28[k] = new_v

for k in uk_info_27:
  if uk_info_27[k] != uk_info_28[k]:
    print(f"【{k}】")
    print("  前:", repr(uk_info_27[k]))
    print("  後:", repr(uk_info_28[k]))

output_path = "uk_info_28.json"
with open(output_path, "w", encoding="utf-8") as f:
  json.dump(uk_info_28, f, ensure_ascii=False, indent=4)

print(f"\nJSONファイルを出力しました: {output_path}")
print(json.dumps(uk_info_28, ensure_ascii=False, indent=4
