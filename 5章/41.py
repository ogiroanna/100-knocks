import time
from google.colab import userdata
from google import genai
from google.genai import errors

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))
CANDIDATE_MODELS = ["gemini-flash-lite-latest", "gemini-3.5-flash", "gemini-3.1-flash-lite", "gemma-4-26b-a4b-it"]

def generate_with_fallback(contents, config=None, retries_per_model=2):
    last_err = None
    for model in CANDIDATE_MODELS:
        for attempt in range(retries_per_model):
            try:
                return client.models.generate_content(model=model, contents=contents, config=config)
            except errors.ServerError as e:
                last_err = e
                if e.code == 503 and attempt < retries_per_model - 1:
                    time.sleep(2 ** attempt)
                    continue
                break
    raise last_err

prompt_41 = """以下の問題と解答例にならい、最後の問題に「解答: ○→○→○」の形式で答えよ。

問題: 日本の近代化に関連するできごとについて述べた次のア～ウを年代の古い順に正しく並べよ。
ア 府知事・県令からなる地方官会議が設置された。
イ 廃藩置県が実施され，中央から府知事・県令が派遣される体制になった。
ウ すべての藩主が，天皇に領地と領民を返還した。
解答: ウ→イ→ア

問題: 江戸幕府の北方での対外的な緊張について述べた次の文ア～ウを年代の古い順に正しく並べよ。
ア レザノフが長崎に来航したが，幕府が冷淡な対応をしたため，ロシア船が樺太や択捉島を攻撃した。
イ ゴローウニンが国後島に上陸し，幕府の役人に捕らえられ抑留された。
ウ ラクスマンが根室に来航し，漂流民を届けるとともに通商を求めた。
解答: ウ→ア→イ

問題: 中居屋重兵衛の生涯の期間におこったできごとについて述べた次のア～ウを，年代の古い順に正しく並べよ。
ア アヘン戦争がおこり，清がイギリスに敗北した。
イ 異国船打払令が出され，外国船を撃退することが命じられた。
ウ 桜田門外の変がおこり，大老の井伊直弼が暗殺された。
解答: イ→ア→ウ

問題: 加藤高明が外務大臣として提言を行ってから、内閣総理大臣となり演説を行うまでの時期のできごとについて述べた次のア～ウを，年代の古い順に正しく並べよ。
ア 朝鮮半島において，独立を求める大衆運動である三・一独立運動が展開された。
イ 関東大震災後の混乱のなかで，朝鮮人や中国人に対する殺傷事件がおきた。
ウ 日本政府が，袁世凱政府に対して二十一カ条の要求を突き付けた。
解答: ウ→ア→イ

問題: 9世紀に活躍した人物に関係するできごとについて述べた次のア～ウを年代の古い順に正しく並べよ。
ア 藤原時平は，策謀を用いて菅原道真を政界から追放した。
イ 嵯峨天皇は，藤原冬嗣らを蔵人頭に任命した。
ウ 藤原良房は，承和の変後，藤原氏の中での北家の優位を確立した。
解答:"""

res_41 = generate_with_fallback(prompt_41)
print(res_41.text.strip())
