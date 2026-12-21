import time
from google.genai import errors

CANDIDATE_MODELS = [
    "gemini-flash-lite-latest", 
    "gemini-3.5-flash",
    "gemini-3.1-flash-lite",
    "gemma-4-26b-a4b-it",
]

def generate_with_fallback(contents, config=None, retries_per_model=2, verbose=False):
    last_err = None
    for model in CANDIDATE_MODELS:
        for attempt in range(retries_per_model):
            try:
                res = client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=config,
                )
                if verbose:
                    print(f"[使用モデル: {model}]")
                return res
            except errors.ServerError as e:
                last_err = e
                if e.code == 503 and attempt < retries_per_model - 1:
                    time.sleep(2 ** attempt)
                    continue
                if verbose:
                    print(f"{model} が 503 のため次のモデルへ切り替えます...")
                break
    raise last_err

prompt_40 = """9世紀に活躍した人物に関係するできごとについて述べた次のア～ウを年代の古い順に正しく並べよ。

ア 藤原時平は，策謀を用いて菅原道真を政界から追放した。
イ 嵯峨天皇は，藤原冬嗣らを蔵人頭に任命した。
ウ 藤原良房は，承和の変後，藤原氏の中での北家の優位を確立した。
"""

res_40 = generate_with_fallback(prompt_40)
print(res_40.text.strip())
