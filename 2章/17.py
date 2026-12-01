# 入力
filename = "popular-names.txt"

# 処理
with open(filename, "r", encoding="utf-8") as f:
    first_cols = [line.rstrip("\n").split("\t")[0] for line in f if line.strip()]

unique_names = sorted(set(first_cols))

# 結果の表示
print("異なり数:", len(unique_names))
print(unique_names)

# 確認コマンド: cut -f 1 popular-names.txt | sort | uniq | wc -l
