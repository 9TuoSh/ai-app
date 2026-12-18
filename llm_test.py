import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
assert api_key, "没有读到 DEEPSEEK_API_KEY"

url = "https://api.deepseek.com/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

body = {
    "model": "deepseek-flash",
    "messages": [{"role": "user", "content": "用一句话介绍你自己"}],
    "stream": False,
    "thinking": {"type": "disabled"},
}

r = requests.post(url, headers=headers, json=body, timeout=60)
print("status:", r.status_code)

if r.status_code == 200:
    data = r.json()
    print(data["choices"][0]["message"]["content"])
else:
    print(r.text)