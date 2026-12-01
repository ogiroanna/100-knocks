with open('popular-names.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

line = input('行数入力:')
for i in range(int(line)):
    print(lines[i].rstrip('\n'))

# 確認コマンド: head -n 5 popular-names.txt
