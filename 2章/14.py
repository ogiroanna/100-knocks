# 入力
filename = "popular-names.txt"

# 処理・結果の表示
with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines[:10]:
    cols = line.rstrip("\n").split("\t")
    print(cols[0])

# 確認コマンド: head -n 10 popular-names.txt | cut -f 1
