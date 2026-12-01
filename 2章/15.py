import math
import os
import shutil

# 入力
filename = "popular-names.txt"
n = int(input("分割数Nを入力（例: 10）: "))
out_dir = "out_15"

# 処理
if os.path.exists(out_dir):
    shutil.rmtree(out_dir)
os.makedirs(out_dir, exist_ok=True)

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

total = len(lines)
base_size, rem = divmod(total, n)
idx = 0

for i in range(n):
    size = base_size + (1 if i < rem else 0)
    chunk = lines[idx : idx + size]
    idx += size
    out_path = os.path.join(out_dir, f"part_{i:02d}.txt")
    with open(out_path, "w", encoding="utf-8") as out_f:
        out_f.writelines(chunk)

# 結果の表示
print(f"完了: {total}行を{n}分割して {out_dir}/ に保存しました。")

# 確認コマンド（例: N=10の場合）: split -n l/10 -d popular-names.txt x_
# 行数指定で合わせる場合: split -l <1ファイルあたりの行数> -d popular-names.txt x_
