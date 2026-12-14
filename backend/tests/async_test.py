import asyncio, time

async def bekle(isim):
    print(f"{isim} başladı")
    await asyncio.sleep(2)
    print(f"{isim} bitti")
    
async def main():
    await asyncio.gather(
        bekle("Ali"),
        bekle("Ayşe"),
        bekle("Can"),
    )
    
baslangic = time.perf_counter()
asyncio.run(main())
print(f"Toplam: {time.perf_counter() - baslangic:.1f} sn")