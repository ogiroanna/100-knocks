import random

# 入力
filename = "popular-names.txt"

# 処理
with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

shuffled = lines.copy()
random.shuffle(shuffled)

# 結果の表示（先頭10行を表示）
for line in shuffled[:10]:
    print(line.rstrip("\n"))

# 確認コマンド: shuf popular-names.txt | head -n 10
