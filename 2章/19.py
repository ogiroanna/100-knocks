# 入力
filename = "popular-names.txt"

# 処理
with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

sorted_lines = sorted(
    lines,
    key=lambda line: int(line.rstrip("\n").split("\t")[2]),
    reverse=True,
)

# 結果の表示（先頭10行を表示）
for line in sorted_lines[:10]:
    print(line.rstrip("\n"))

# 確認コマンド: sort -t $'\t' -k 3,3nr popular-names.txt | head -n 10
