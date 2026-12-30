from fastapi import Request


def flash(request: Request, text: str, category: str = "info") -> None:
    messages = request.session.setdefault("messages", [])
    messages.append({"text": text, "category": category})


def get_flashed_messages(request: Request) -> list[dict[str, str]]:
    return request.session.pop("messages", [])