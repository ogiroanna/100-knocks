import re

uk_info_27 = {}

for k, v in uk_info_26.items():
  new_v = v
  new_v = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", new_v)
  new_v = re.sub(r"\[\[([^\]]+)\]\]", r"\1", new_v)
  uk_info_27[k] = new_v

for k in uk_info_26:
  if uk_info_26[k] != uk_info_27[k]:
    print(f"【{k}】")
    print("  前:", repr(uk_info_26[k]))
    print("  後:", repr(uk_info_27[k]))

print(json.dumps(uk_info_27, ensure_ascii=False, indent=4))
