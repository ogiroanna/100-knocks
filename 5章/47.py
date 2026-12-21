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

prompt_47 = f"""以下の川柳それぞれの面白さを1〜10の10段階で評価してください。
出力は「番号: スコア (一言理由)」の形式にしてください。

{senryu_list}
"""
res_47 = generate_with_fallback(prompt_47)
print("\n=== 評価 ===")
print(res_47.text.strip())
