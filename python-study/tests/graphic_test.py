import json
import matplotlib.pyplot as plt

with open("python-study/results/concurrency.json", encoding="utf-8") as f:
    data = json.load(f)
        
users_ollama = [t["kullanici_sayisi"] for t in data["testler"]]
ttfts_ollama = [t["ort_ttft_ms"] for t in data["testler"]]
toplam_hizlar_ollama = [t["toplam_hiz"] for t in data["testler"]]

with open("python-study/results/concurrency_openai.json", encoding="utf-8") as f:
    data = json.load(f)
    
users_openai = [t["kullanici_sayisi"] for t in data["testler"]]
ttfts_openai = [t["ort_ttft_ms"] for t in data["testler"]]
toplam_hizlar_openai = [t["toplam_hiz"] for t in data["testler"]]

plt.figure()
plt.xticks(users_ollama)
plt.plot(users_ollama, ttfts_ollama, marker="o", label="ollama kütüphanesi")
plt.plot(users_openai, ttfts_openai, marker="o", label="openai kütüphanesi")
plt.xlabel("Kullanıcı Sayısı")
plt.ylabel("TTFT (ms)")
plt.grid(True)
plt.legend()
plt.savefig("python-study/results/deneme1.png")


plt.figure()
plt.xticks(users_ollama)
plt.plot(users_ollama, toplam_hizlar_ollama, marker="o", label="ollama kütüphanesi")
plt.plot(users_openai, toplam_hizlar_openai, marker="o", label="ollama kütüphanesi")
plt.ylim(0, 50)
plt.xlabel("Kullanıcı Sayısı")
plt.ylabel("Toplam Hız (token/s)")
plt.grid(True)
plt.legend()
plt.savefig("python-study/results/deneme2.png")

plt.show()