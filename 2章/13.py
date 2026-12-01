# 入力
filename = "popular-names.txt"

# 処理・結果の表示
with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines[:10]:
    print(line.replace("\t", " "), end="")

# 確認コマンド1: head -n 10 popular-names.txt | tr '\t' ' '
# 確認コマンド2: head -n 10 popular-names.txt | sed 's/\t/ /g'
