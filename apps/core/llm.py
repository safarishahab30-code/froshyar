import json

import httpx
from django.conf import settings

from .schemas import LLMReply


class LLMError(Exception):
    pass


class LLMClient:
    def __init__(self, base_url: str | None = None, model: str | None = None, timeout: float | None = None):
        self.base_url = (base_url or settings.LLM_BASE_URL).rstrip("/")
        self.model = model or settings.LLM_MODEL
        self.timeout = timeout or settings.LLM_TIMEOUT
        self.fake = getattr(settings, "LLM_FAKE", False)

    def ask(self, prompt: str, system: str = "") -> str:
        if self.fake:
            return json.dumps(
                {
                    "answer": "(حالت آزمایشی) سلام! پیامت به دستم رسید. برای دیدن جواب واقعی، LLM_FAKE را 0 کن.",
                    "confident": True,
                    "confidence": 0.9,
                    "order_intent": None,
                },
                ensure_ascii=False,
            )
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        if system:
            payload["system"] = system
        try:
            r = httpx.post(f"{self.base_url}/api/generate", json=payload, timeout=self.timeout)
            r.raise_for_status()
            return r.json().get("response", "")
        except httpx.HTTPError as e:
            raise LLMError(f"LLM request failed: {e}") from e

    def ask_json(self, prompt: str, system: str = "") -> LLMReply:
        raw = self.ask(prompt, system=system)
        try:
            data = json.loads(raw[raw.find("{") : raw.rfind("}") + 1])
            return LLMReply.model_validate(data)
        except Exception:
            return LLMReply(answer=raw.strip(), confident=False)
