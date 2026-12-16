"""configs/models.yaml + .env okur, seçilen model için OpenAI istemcisi döndürür."""
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv
from openai import AsyncOpenAI

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def load_config():
    with open(ROOT / "configs" / "models.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def data_dir():
    return (ROOT / os.getenv("DATA_DIR", "../local_vs_cloud_llm_data")).resolve()


def get_model(config, model_id):
    for m in config["models"]:
        if m["id"] == model_id:
            return m
    raise KeyError(f"models.yaml içinde yok: {model_id}")


def make_client(config, model):
    env = config["environments"][model["env"]]
    base_url = env.get("base_url") or os.getenv(env.get("base_url_env") or "")
    api_key = os.getenv(env["api_key_env"]) if env.get("api_key_env") else "ollama"
    if not base_url or not api_key:
        raise ValueError(f"{model['env']} için base_url/api_key eksik (.env'e bak)")
    return AsyncOpenAI(base_url=base_url, api_key=api_key)
