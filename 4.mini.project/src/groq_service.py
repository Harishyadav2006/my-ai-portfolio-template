import json
import os
from pathlib import Path
from groq import Groq

class GroqConfigurationError(RuntimeError):
    pass

class GroqServiceError(RuntimeError):
    pass

PROMPT_DIR = Path(__file__).resolve().parent.parent / "prompts"

class GroqNarrator:
    def __init__(self):
        try:
            import streamlit as st
            secret_key = st.secrets.get("GROQ_API_KEY", "")
            secret_model = st.secrets.get("GROQ_MODEL", "")
        except Exception:
            secret_key, secret_model = "", ""
        self.api_key = secret_key or os.getenv("GROQ_API_KEY")
        self.model = secret_model or os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        if not self.api_key:
            raise GroqConfigurationError("Groq API key not found. Set GROQ_API_KEY in .env or Streamlit Secrets.")
        self.client = Groq(api_key=self.api_key)

    def _complete(self, system_prompt, user_payload):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": json.dumps(user_payload, default=str)},
                ],
                temperature=0.2,
                max_tokens=450,
                timeout=30,
            )
            content = response.choices[0].message.content
            if not content or not content.strip():
                raise GroqServiceError("Groq returned an empty response.")
            return content.strip()
        except GroqServiceError:
            raise
        except Exception as exc:
            raise GroqServiceError(f"Groq API request failed: {exc}") from exc

    def trend_narrative(self, symbol, start_date, end_date, stats, data):
        prompt = (PROMPT_DIR / "trend_narrator.txt").read_text(encoding="utf-8")
        # Send aggregate statistics and at most five notable observations, never the full CSV.
        sample = data[["date", "close", "daily_return_pct"]].dropna().tail(5).to_dict("records")
        payload = {"symbol": symbol, "date_range": [str(start_date), str(end_date)], "verified_statistics": stats, "recent_observations": sample}
        return self._complete(prompt, payload)

    def compare_narrative(self, comparison):
        prompt = (PROMPT_DIR / "comparison_prompt.txt").read_text(encoding="utf-8")
        return self._complete(prompt, {"verified_comparison_statistics": comparison.to_dict("records")})

    def explain_term(self, term):
        prompt = (PROMPT_DIR / "technical_explanation.txt").read_text(encoding="utf-8")
        return self._complete(prompt, {"term": term})
