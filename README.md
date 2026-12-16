# local_vs_cloud_llm

Açık ağırlıklı LLM'lerin Türkçe belgeye dayalı soru-cevapta karşılaştırılması:
ÇMF-AI-LAB (DGX Spark, kurum içi) ve EVREN (SSB, OpenAI uyumlu API).
Ölçütler: doğruluk, halüsinasyon, belgeye sadakat, hız, ölçeklenme, bellek, maliyet.

## Yapı

```
configs/models.yaml       ortamlar (local / cmf_ai_lab / evren), modeller, üretim ayarları
prompts/system_prompt_v1.txt
benchmark/                deney kodu (config.py: ortam seçip istemci kurar)
results/                  ham çıktılar: model_kosul_tarih.jsonl
eval/                     puanlama ve istatistik
python-study/             öğrenme alıştırmaları ve ilk ölçümler
```

## Veri

Belgeler ve sorular **ayrı özel repoda** tutulur (eğitim verisine sızmasın diye), tez sonunda yayımlanır.
Özel repoyu bu reponun yanına klonla ve `.env` içinde `DATA_DIR` ile göster:

```
cp .env.example .env
pip install -r benchmark/requirements.txt
```

Her sonuç dosyası kullanılan soru seti sürümünü (`questions-vX.Y` etiketi) yazar.
