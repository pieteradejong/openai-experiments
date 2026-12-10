"""performReqWithStreaming prints the streamed chat deltas; no network."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))


def test_streams_chat_deltas(monkeypatch, capsys):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_ORG_ID", "test-org")
    import main

    chunks = [
        {"choices": [{"delta": {"role": "assistant"}}]},
        {"choices": [{"delta": {"content": "Hello"}}]},
        {"choices": [{"delta": {"content": ", Python"}}]},
    ]
    events = [SimpleNamespace(data=json.dumps(c)) for c in chunks]
    events.append(SimpleNamespace(data="[DONE]"))
    posted = {}

    def fake_post(url, **kwargs):
        posted["url"] = url
        posted["auth"] = kwargs["headers"]["Authorization"]
        return SimpleNamespace(status_code=200, text="")

    monkeypatch.setattr(main.requests, "post", fake_post)
    monkeypatch.setattr(main.sseclient, "SSEClient", lambda _r: SimpleNamespace(events=lambda: events))

    main.performReqWithStreaming()

    assert capsys.readouterr().out == "Hello, Python"
    assert posted["url"].endswith("/v1/chat/completions")
    assert posted["auth"] == "Bearer test-key"
