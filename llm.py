import os
import requests
from dotenv import load_dotenv

load_dotenv()


def ask_llm(message: str) -> str:
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("DEEPSEEK_API_KEY 未设置")

    url = "https://api.deepseek.com/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    body = {
        "model": "deepseek-flash",
        "messages": [{"role": "user", "content": message}],
        "stream": False,
        "thinking": {"type": "disabled"},
    }

    r = requests.post(url, headers=headers, json=body, timeout=60)
    r.raise_for_status()
    data = r.json()
    return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    print(ask_llm("用一句话介绍你自己"))