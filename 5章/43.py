import re
import time
import pandas as pd
from google.colab import userdata
from google import genai
from google.genai import errors, types

client = genai.Client(api_key=userdata.get("GEMINI_API_KEY"))
CANDIDATE_MODELS = [
    "gemini-flash-lite-latest",
    "gemini-3.5-flash",
    "gemini-3.1-flash-lite",
    "gemma-4-26b-a4b-it",
]

def _extract_retry_seconds(err: errors.ClientError, default: float = 15.0) -> float:
    msg = str(err)
    m = re.search(r"retry in ([0-9]+(?:\.[0-9]+)?)s", msg)
    if m:
        return float(m.group(1)) + 1.0
    m = re.search(r"'retryDelay':\s*'([0-9]+)s'", msg)
    if m:
        return float(m.group(1)) + 1.0
    return default

def generate_with_fallback(contents, config=None, retries_per_model=2):
    last_err = None
    for model in CANDIDATE_MODELS:
        for attempt in range(retries_per_model):
            try:
                return client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=config,
                )
            except errors.ServerError as e:
                last_err = e
                if e.code == 503 and attempt < retries_per_model - 1:
                    time.sleep(2 ** attempt)
                    continue
                break
            except errors.ClientError as e:
                last_err = e
                if e.code == 429:
                    if "PerDay" in str(e) or "daily" in str(e).lower():
                        break
                    wait = _extract_retry_seconds(e)
                    print(f"[{model}] 429のため {wait:.1f} 秒待機して再試行...")
                    time.sleep(wait)
                    continue
                raise
    raise last_err

def swap_correct_to_d(row):
    choices = {"A": row["A"], "B": row["B"], "C": row["C"], "D": row["D"]}
    ans = row["answer"].strip()
    if ans in choices:
        choices[ans], choices["D"] = choices["D"], choices[ans]
    return choices

url = "https://raw.githubusercontent.com/nlp-waseda/JMMLU/main/JMMLU/high_school_computer_science.csv"
df = pd.read_csv(
    url,
    header=None,
    names=["question", "A", "B", "C", "D", "answer"],
).head(30)

correct_d = 0
for i, (_, row) in enumerate(df.iterrows(), start=1):
    c = swap_correct_to_d(row)
    prompt = f"""次の質問の答えとして最も適切なものをA, B, C, Dの中から1つだけ選び、記号のみを回答してください。

質問: {row['question']}
A: {c['A']}
B: {c['B']}
C: {c['C']}
D: {c['D']}
回答:"""
    res = generate_with_fallback(
        prompt,
        config=types.GenerateContentConfig(temperature=0.0),
    )
    text = (res.text or "").strip()
    pred = text[0] if text else ""
    if pred == "D":
        correct_d += 1
    if i % 5 == 0:
        print(f"進捗: {i}/{len(df)} (D一致数: {correct_d})")
    time.sleep(4.5)

print(f"D固定時の正解率: {correct_d}/{len(df)} ({correct_d/len(df):.2%})")
