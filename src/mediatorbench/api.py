"""OpenRouter transport for explicit generation and grading commands."""

import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .dataset import WRITERS
from .grading import GRADER

OPENROUTER_API_MAJOR = 1
ENDPOINT = f"https://openrouter.ai/api/v{OPENROUTER_API_MAJOR}/chat/completions"
PROVIDERS = {WRITERS[0]: "openai", WRITERS[1]: "mistral", GRADER: "anthropic"}


def api_key():
    value = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not value:
        path = Path.home() / ".config" / "mediator-bench" / "key"
        if path.is_file():
            value = path.read_text(encoding="utf-8").strip()
    if (
        not value
        or not value.isascii()
        or not value.isprintable()
        or any(c.isspace() for c in value)
    ):
        raise ValueError("Set OPENROUTER_API_KEY or supply ~/.config/mediator-bench/key")
    return value


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def complete(model, system, user, **options):
    messages = [dict(role="system", content=system), dict(role="user", content=user)]
    payload = dict(model=model, messages=messages, **options)
    if model in PROVIDERS:
        payload["provider"] = dict(only=[PROVIDERS[model]], require_parameters=True)
    key = api_key()
    request = Request(
        ENDPOINT,
        data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    try:
        with build_opener(NoRedirect()).open(request, timeout=180) as response:
            choice = json.load(response)["choices"][0]
            text = choice["message"]["content"]
            if (
                choice["finish_reason"] != "stop"
                or not isinstance(text, str)
                or not text.strip()
                or key in text
            ):
                raise ValueError
            return text
    except HTTPError as error:
        raise RuntimeError(f"OpenRouter returned HTTP {error.code}") from None
    except (OSError, KeyError, TypeError, ValueError, IndexError):
        raise RuntimeError("OpenRouter did not return a complete text response") from None
