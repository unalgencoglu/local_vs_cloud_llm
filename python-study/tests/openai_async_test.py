import asyncio, json, time
from openai import AsyncOpenAI

client = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODEL = "qwen3.5:9b"
SORU = "Yapay zeka nedir? 3 cümleyle anlat."

async def tek_istek(kullanici_no):
    ttft = None
    cikis_token = None
    baslangic = time.perf_counter()
    
    akis = await client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": SORU}],
        temperature=0,
        stream=True,
        stream_options={"include_usage": True},
        reasoning_effort="none",
    )
    
    async for parca in akis:
        if parca.choices and parca.choices[0].delta.content:
            if ttft is None:
                ttft = time.perf_counter() - baslangic
        if parca.usage:
            cikis_token = parca.usage.completion_tokens
        
    return {"kullanici": kullanici_no, "ttft_ms": round(ttft * 1000), "cikis_token": cikis_token}
    
    
async def test(kullanici_sayisi):
    baslangic = time.perf_counter()
    gorevler = [tek_istek(i) for i in range(kullanici_sayisi)]
    sonuclar = await asyncio.gather(*gorevler)
    toplam_sure = time.perf_counter() - baslangic
    
    toplam_token = sum(s["cikis_token"] for s in sonuclar)
    toplam_hiz = toplam_token / toplam_sure
    ort_ttft = sum(s["ttft_ms"] for s in sonuclar) / len(sonuclar)
    
    print(f"{kullanici_sayisi} kullanıcı: toplam {toplam_hiz:.1f} token/s, ort. TTFT {ort_ttft:.0f} ms")
    return{
        "kullanici_sayisi": kullanici_sayisi,
        "toplam_sure_sn": round(toplam_sure, 2),
        "toplam_hiz": round(toplam_hiz, 1),
        "ort_ttft_ms": round(ort_ttft),
        "detay": sonuclar,
    }
    
async def main():
    await tek_istek(0)
    
    tum_testler = []
    for n in [1, 4, 8, 16]:
        tum_testler.append(await test(n))
        
    kayit = {"donanim": "RTX 4060", "model": MODEL, "soru": SORU, "testler": tum_testler}
    
    with open("python-study/results/concurrency_openai.json", "w", encoding="utf-8") as f:
        json.dump(kayit, f, ensure_ascii=False, indent=2)
        
asyncio.run(main())