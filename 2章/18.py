from collections import Counter

# 入力
filename = "popular-names.txt"

# 処理
with open(filename, "r", encoding="utf-8") as f:
    first_cols = [line.rstrip("\n").split("\t")[0] for line in f if line.strip()]

counts = Counter(first_cols)
ranked = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

# 結果の表示
for name, cnt in ranked:
    print(f"{cnt}\t{name}")

# 確認コマンド: cut -f 1 popular-names.txt | sort | uniq -c | sort -nr
