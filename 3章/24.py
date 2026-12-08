import os
import re

input_file = "output/knock20.txt"
os.makedirs("output", exist_ok=True)
output_file = "output/knock24.txt"

with (
    open(input_file, "r", encoding="utf-8") as input_f,
    open(output_file, "w", encoding="utf-8") as output_f,
):
  text = input_f.read()

  results = []

  for m in re.finditer(r"\[\[(?:ファイル|File):([^\]|]+)", text):
    filename = m.group(1).strip()
    if filename not in results:
      results.append(filename)

  for m in re.finditer(
      r"^\|\s*(?:国旗画像|地図画像|位置画像)\s*=\s*(.+)$", text, re.MULTILINE
  ):
    filename = m.group(1).strip()

    inner = re.search(r"\[\[(?:ファイル|File):([^\]|]+)", filename)
    if inner:
      filename = inner.group(1).strip()
    if filename and filename not in results:
      results.append(filename)

  for filename in results:
    output_f.write(filename + "\n")
    print(filename)
