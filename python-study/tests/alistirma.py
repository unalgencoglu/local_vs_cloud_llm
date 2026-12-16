import numpy as np
import pandas as pd
import json, random
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

"""
sicakliklar = np.array([0, 15, 30, 100])

print(f"celsius -> fahrenheit: {sicakliklar * (9/5) + 32}")

sayilar = np.arange(1, 11, 1)

print(f"1-10 arası olan sayıların karelerinin toplamı: {(sayilar ** 2).sum()}")

a = np.array([1, 2, 3])
b = np.array([1, 2.5, 3])

print(a.dtype)
print(b.dtype)

notlar = np.array([45, 78, 92, 33, 60, 82, 50, 71])
kisisayisi = notlar[notlar >= 50]

print(kisisayisi, kisisayisi.shape)
print(np.argmax(notlar))

yeninotlar = notlar.copy()
yeninotlar[yeninotlar < 50] = 50
print(yeninotlar)

print(np.where( notlar > 50, "geçti", "kaldı"))

m = np.array([[1, 2, 3],
              [4, 5, 6]])

print(m)
print(m.shape)
print(m[1, 2])
print(m[:, 0])
print(m[0])

print(np.arange(6).reshape(2, 3))

print(m.sum())
print(m.sum(axis=0))
print(m.sum(axis=1))

n = np.array([[70, 85, 60, 90],
              [55, 40, 75, 80],
              [95, 88, 92, 70]])

print(n.mean(axis=1))
print(n.mean(axis=0))
print(n[1, 2])

k = np.array([3, 4, 2, 3])
carpim = n * k

print(carpim.sum(axis=1) / k.sum())


x = np.array([2, 4, 4, 5, 7, 9, 100])

print(x.mean())
print(np.median(x))
print(x.std())
print(x.var())
print(x.min())
print(x.max())
print(x.argmin())
print(np.percentile(x, [25, 50, 75]))
print(np.sort(x))
print(np.argsort(x))
print(np.unique(x, return_counts=True))
print(np.cumsum(x))

rng = np.random.default_rng(42)

print(rng.integers(1, 7, size=10)) # 1-6 arası rastgele 10 rakam
print(rng.normal(170, 10, size=1000)) # ortalaması 170, standart sapması 10 olan 1000 sayı
print(rng.choice(["a", "b", "c", "d"], size=5))
print(rng.shuffle())

rng = np.random.default_rng(0)

zar_sonuclari = rng.integers(1, 7, 10000)
print(np.unique(zar_sonuclari, return_counts=True))

ilk_zar = rng.integers(1, 7, 10000)
ikinci_zar = rng.integers(1, 7, 10000)

toplam = ilk_zar + ikinci_zar

yeni_dizi = toplam == 7

print(yeni_dizi.mean())

boy = rng.normal(170, 10, size=1000)
ort = boy.mean()
s = boy.std()

kosul = (boy >= ort - s) & (boy <= ort + s)
kosul_ort = kosul.mean()

print(kosul_ort)
"""

"""df = pd.DataFrame({
    "isim": ["Ali", "Ayşe", "Can", "Deniz"],
    "yas": [21, 22, 20, 23],
    "sehir": ["İzmir", "Ankara", "İzmir", "Bursa"],
    "not": [85, 92, 58, 74],
})"""

"""
print(df.head())
print(df["not"])
print(df[["not", "isim"]])
print(df.loc[1])
print(df.iloc[0:2])
print(df.loc[0, "isim"])
print(df["sehir"].value_counts())

not_ort = df["not"].describe()
secili_sutunlar = df[["isim", "sehir"]]
yas_ort = df["yas"].mean()

print(df.loc[2, "not"])
print(df["sehir"].value_counts())

df["gecti"] = df["not"] >= 60
df["harf"] = np.where(df["not"] >= 85, "A", "B")
df["not_yuzde"] = df["not"] / 100
df["isim_buyuk"] = df["isim"].str.upper()
df["kategori"] = df["yas"].apply(lambda y: "genç" if y < 22 else "büyük")

print(df.head())

print(
df.sort_values("not", ascending=False),
df.sort_values(["sehir", "not"]),
df.nlargest(2, "not")
)

izmirde_olmayanlar = df[df["sehir"] != "İzmir"]

df["not_10"] = df["not"] / 10

def durum_bul(n):
    if n >= 80:
        return "iyi"
    elif n >= 60:
        return "orta"
    else:
        return "zayıf"

df["durum"] = df["not"].apply(durum_bul)
print(df.head())

yas_siralamasi = df.sort_values("yas", ascending=False)[["yas", "isim"]]

print(yas_siralamasi)

not_ort = df["not"].mean()
yeni_dizi = df[df["not"] > not_ort]

print(yeni_dizi["isim"].tolist())
"""

"""satis = pd.DataFrame({
    "magaza": ["A", "B", "A", "C", "B", "A", "C", "B"],
    "urun":   ["elma", "elma", "armut", "elma", "armut", "elma", "armut", "elma"],
    "adet":   [10, 5, 8, 12, 7, 3, 9, 6],
    "fiyat":  [4, 4, 6, 4, 6, 4, 6, 4],
})

satis.groupby("magaza")["adet"].sum()
satis.groupby("magaza")["adet"].mean()
satis.groupby("magaza").size()
satis.groupby(["magaza", "urun"])["adet"].sum()

satis.groupby("magaza").agg(
    toplam_adet=("adet", "sum"),
    ort_fiyat=("fiyat", "mean"),
    islem=("adet", "count")
)"""

"""satis["ciro"] = satis["adet"] * satis["fiyat"]

toplam_ciro = satis.groupby("magaza")["ciro"].sum()

print(toplam_ciro)
print(toplam_ciro.idxmax())

agg_islemler = satis.groupby("urun").agg(
    toplam_adet=("adet", "sum"),
    ortalama_adet=("adet", "mean"),
)

print(agg_islemler)

print(satis.groupby(["magaza", "urun"])["ciro"].sum().reset_index())

kontrol = toplam_ciro[toplam_ciro > 90]

print(kontrol)"""

"""ogrenci = pd.DataFrame({"id": [1, 2, 3], 
                        "isim": ["Ali", "Ayşe", "Can"]})
sinav   = pd.DataFrame({"id": [1, 1, 2, 4], 
                        "ders": ["mat", "fiz", "mat", "mat"], 
                        "puan": [80, 70, 90, 60]})

pd.merge(ogrenci, sinav, on="id")
pd.merge(ogrenci, sinav, on="id", how="left")
pd.concat([df1, df2])

print(pd.merge(ogrenci, sinav, on="id"))

left_merge = pd.merge(ogrenci, sinav, on="id", how="left").fillna(0)
ortalama_puan = left_merge.groupby("isim")["puan"].mean()

print(ortalama_puan)

inner_sonuc = pd.merge(ogrenci, sinav, on="id")

inner_sonuc.pivot_table(index="isim", columns="ders", values="puan")

print(inner_sonuc)"""

"""def test(kullanici_sayisi):
    sonuclar = [{"kullanici": i, "ttft_ms": random.randint(50, 9000)} for i in range(kullanici_sayisi)]
    ort_ttft = sum(s["ttft_ms"] for s in sonuclar) / len(sonuclar)
    print(f"{kullanici_sayisi} kullanıcı: ort. TTFT {ort_ttft:.0f} ms")
    return {
        "kullanici_sayisi": kullanici_sayisi,
        "ort_ttft_ms": round(ort_ttft),
        "detay": sonuclar
    }
    
tum_testler = []
for n in [1, 2, 4, 8]:
    tum_testler.append(test(n))
    
kayit = {"donanim": "RTX4060", "testler": tum_testler}

with open("deneme.json", "w", encoding="utf-8") as f:
    json.dump(kayit, f, ensure_ascii=False, indent=2)"""
    
"""x = [1, 2, 4, 8]
y = [59, 1401, 3986, 9044]

plt.plot(x, y)
plt.bar(x, y)
plt.xlabel("Kullanıcı sayısı")
plt.ylabel("TTFT (ms)")
plt.grid(True)
plt.savefig("deneme.png")
plt.legend()
plt.show()"""

"""sonuclar = [
    {"isim": "İsmet Paşa",           "gercek": True,  "model": True},
    {"isim": "Ali Fuat Paşa",        "gercek": True,  "model": False},
    {"isim": "Yakup Şevki Paşa",     "gercek": True,  "model": True},
    {"isim": "Nurettin Paşa",        "gercek": True,  "model": True},
    {"isim": "Kâzım Karabekir Paşa", "gercek": False, "model": True},   
    {"isim": "Halil Paşa",           "gercek": False, "model": False},
    {"isim": "Uydurma Paşa",         "gercek": False, "model": True},   
]

dogru_evet = sum(1 for s in sonuclar if s["gercek"] and s["model"])
unutulan = sum(1 for s in sonuclar if s["gercek"] and not s["model"])
yanlis_evet = sum(1 for s in sonuclar if not s["gercek"] and s["model"])
dogru_hayir = sum(1 for s in sonuclar if not s["gercek"] and not s["model"])

dogruluk = (dogru_evet + dogru_hayir) / len(sonuclar)
precision = dogru_evet / (dogru_evet + yanlis_evet)
recall = dogru_evet / (dogru_evet + unutulan)
print(f"Dogruluk {dogruluk:.0%}, precision {precision:.0%}, recall {recall:.0%}")

gercek = [s["gercek"] for s in sonuclar]
tahmin = [s["model"] for s in sonuclar]

cm = confusion_matrix(gercek, tahmin)
disp = ConfusionMatrixDisplay(cm, display_labels=["Yapmadı", "Yaptı"])
disp.plot(cmap="Blues")
disp.ax_.set_xlabel("Model tahmini")
disp.ax_.set_ylabel("Gerçek")
plt.show()"""