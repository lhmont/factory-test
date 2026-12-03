"""Small text helpers for the factory test repo."""
import re
import unicodedata


def slugify(title: str) -> str:
    """Turn a title into a URL slug: lowercase words joined by dashes.

    Accented letters fold to their plain letter ("é" -> "e").
    """
    decomposed = unicodedata.normalize("NFKD", title)
    plain = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    words = re.findall(r"[a-z0-9]+", plain.lower())
    return "-".join(words)
