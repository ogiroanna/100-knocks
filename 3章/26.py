import re

uk_info_26 = {}

for k, v in uk_info.items():
  new_v = v
  new_v = re.sub(r"'{5}", "", new_v)
  new_v = re.sub(r"'{3}", "", new_v)
  new_v = re.sub(r"'{2}", "", new_v)

  new_k = "ISO3166-1" if k == "ISO 3166-1" else k
  uk_info_26[new_k] = new_v

for k, v26 in uk_info_26.items():
  orig_k = "ISO 3166-1" if k == "ISO3166-1" else k
  v25 = uk_info[orig_k]
  if v25 != v26:
    print(f"【{k}】")
    print("  前:", repr(v25))
    print("  後:", repr(v26))

print(json.dumps(uk_info_26, ensure_ascii=False, indent=4))
