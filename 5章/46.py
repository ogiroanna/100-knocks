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

res_46 = generate_with_fallback("「人工知能と音楽」をお題にして、面白い川柳（五・七・五）を10個作成し、番号を振って出力してください。")
senryu_list = res_46.text.strip()
print("=== 川柳 ===")
print(senryu_list)
