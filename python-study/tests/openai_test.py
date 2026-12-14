import time
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

baslangic = time.perf_counter()
ttft = None

akis = client.chat.completions.create(
    model="qwen3.5:9b",
    messages=[{"role": "user", "content": "Yapay zeka nedir? 3 cümleyle anlat."}],
    temperature=0,
    stream=True,
    stream_options={"include_usage": True},
    reasoning_effort="none",
)

for parca in akis:
    if parca.choices and parca.choices[0].delta.content:
        if ttft is None:
            ttft = time.perf_counter() - baslangic
        print(parca.choices[0].delta.content, end="", flush=True)
    if parca.usage:
        cikis_token = parca.usage.completion_tokens
        
print(f"\nTTFT: {ttft * 1000:.0f}, çıkış tokeni: {cikis_token}")