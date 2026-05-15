from typing import Any

_session: dict[str, list[dict[str, Any]]] = {
    "rewrites": [],
    "audits": [],
    "preferences": {},
}


def save_rewrite(original: str, rewritten: str, score: float, copy_type: str):
    _session["rewrites"].append({
        "original": original,
        "rewritten": rewritten,
        "score": score,
        "copy_type": copy_type,
    })


def save_audit(url: str, score: float, fixes: list[dict]):
    _session["audits"].append({
        "url": url,
        "score": score,
        "fixes": fixes,
    })


def get_history() -> dict:
    return {
        "rewrites": _session["rewrites"],
        "audits": _session["audits"],
    }


def set_preference(key: str, value: str):
    _session["preferences"][key] = value


def get_preference(key: str, default: str = "") -> str:
    return _session["preferences"].get(key, default)
