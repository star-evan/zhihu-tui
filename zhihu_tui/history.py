from __future__ import annotations

import json
import time
from pathlib import Path

HISTORY = Path.home() / ".config" / "zhihu-tui" / "history.json"
LIMIT = 200


def load_history() -> list[dict]:
    try:
        data = json.loads(HISTORY.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return data if isinstance(data, list) else []


def add_history(title: str, author: str, url: str, aid: str | None, qid: str | None) -> None:
    items = [i for i in load_history() if i.get("url") != url]
    items.insert(0, {"title": title, "author": author, "url": url, "aid": aid, "qid": qid, "ts": int(time.time())})
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    HISTORY.write_text(json.dumps(items[:LIMIT], ensure_ascii=False), encoding="utf-8")
