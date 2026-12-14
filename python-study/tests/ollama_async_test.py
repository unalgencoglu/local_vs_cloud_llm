import json, time, asyncio
from ollama import AsyncClient

MODEL = "qwen3.5:9b"
client = AsyncClient()
SORU = "Yapay zeka nedir? 3 cümleyle anlat"

async def tek_istek(kullanici_no):
    mesajlar = [{"role": "user", "content": SORU}]
    ttft = None
    baslangic = time.perf_counter()
    
    async for parca in await client.chat(model=MODEL, messages=mesajlar, stream=True, think=False, options={"temperature": 0}):
        if ttft is None:
            ttft = time.perf_counter() - baslangic
        son_parca = parca
    
    return {
        "kullanici": kullanici_no,
        "ttft_ms": round(ttft * 1000),
        "cikis_token": son_parca["eval_count"],
    }
    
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
    
    with open("python-study/results/concurrency.json", "w", encoding="utf-8") as f:
        json.dump(kayit, f, ensure_ascii=False, indent=2)
        
asyncio.run(main())