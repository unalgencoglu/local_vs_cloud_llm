import json
import matplotlib.pyplot as plt

with open("python-study/results/concurrency.json", encoding="utf-8") as f:
    data = json.load(f)
    
users = [t["kullanici_sayisi"] for t in data["testler"]]
ttfts = [t["ort_ttft_ms"] for t in data["testler"]]
toplam_hizlar = [t["toplam_hiz"] for t in data["testler"]]

plt.figure()
plt.xticks(users)
plt.plot(users, ttfts, marker="o")
plt.xlabel("Kullanıcı Sayısı")
plt.ylabel("TTFT (ms)")
plt.grid(True)
plt.savefig("python-study/results/deneme1.png")

plt.figure()
plt.xticks(users)
plt.plot(users, toplam_hizlar, marker="o")
plt.ylim(0, 50)
plt.xlabel("Kullanıcı Sayısı")
plt.ylabel("Toplam Hız (token/s)")
plt.grid(True)
plt.savefig("python-study/results/deneme2.png")

plt.show()