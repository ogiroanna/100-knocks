# 入力
filename = "popular-names.txt"
n = int(input("行数入力: "))

# 処理・結果の表示
with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines[-n:] if n > 0 else []:
    print(line.rstrip("\n"))

# 確認コマンド: tail -n 3 popular-names.txt
