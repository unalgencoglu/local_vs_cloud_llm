import asyncio, sys, time
from config import load_config, get_model, make_client, ROOT

async def main(model_id):
    config = load_config()
    model = get_model(config, model_id)
    client = make_client(config, model)
    system = (ROOT / "prompts" / "system_prompt_v1.txt").read_text(encoding="utf-8")
    soru = "TBMM hangi tarihte açıldı?"
    
    ttft = None
    cikis_token = None
    baslangic = time.perf_counter()
    
    ekstra = {}
    if model.get("env") == "local":
        ekstra["reasoning_effort"] = "none"
    
    akis = await client.chat.completions.create(
        model=model["name"],
        messages=[
            {"role": "system", "content": system},    
            {"role": "user", "content": soru},
        ],
        temperature=config["generation"]["temperature"],
        stream=True,
        stream_options={"include_usage": True},
        **ekstra,
    )
    
    async for parca in akis:
        if parca.choices and parca.choices[0].delta.content:
            if ttft is None:
                ttft = time.perf_counter() - baslangic
            print(parca.choices[0].delta.content, end="", flush=True)
        if parca.usage:
            cikis_token = parca.usage.completion_tokens  
        
    print(f"\n\nTTFT: {ttft:.2f} sn , Çıkış token: {cikis_token}")

asyncio.run(main(sys.argv[1]))