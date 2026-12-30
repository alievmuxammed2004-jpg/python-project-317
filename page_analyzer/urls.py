from urllib.parse import urlsplit, urlunsplit


def is_valid_url(value: str) -> bool:
    if not value or value != value.strip() or len(value) > 255:
        return False
    if any(character.isspace() for character in value):
        return False

    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError:
        return False

    return (
        parsed.scheme in {"http", "https"}
        and bool(hostname)
        and parsed.username is None
        and parsed.password is None
        and not parsed.netloc.endswith(":")
        and (port is None or 1 <= port <= 65535)
    )


def normalize_url(value: str) -> str:
    parsed = urlsplit(value)
    return urlunsplit(
        (
            parsed.scheme,
            parsed.netloc,
            parsed.path.rstrip("/"),
            parsed.query,
            parsed.fragment,
        )
    )