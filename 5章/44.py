import time
from google.colab import userdata
from google import genai
from google.genai import errors, types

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

q1 = "つばめちゃんは渋谷駅から東急東横線に乗り、自由が丘駅で乗り換えました。東急大井町線の大井町方面の電車に乗り換えたとき、各駅停車に乗車すべきところ、間違えて急行に乗車してしまったことに気付きました。自由が丘の次の急行停車駅で降車し、反対方向の電車で一駅戻った駅がつばめちゃんの目的地でした。目的地の駅の名前を答えてください。"
history = [types.Content(role="user", parts=[types.Part(text=q1)])]
res1 = generate_with_fallback(history)
print("=== 応答 ===")
print(res1.text.strip())

