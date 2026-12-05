"""Small text helpers for the factory test repo."""
import re
import unicodedata


def slugify(title: str, max_length: int | None = None) -> str:
    """Turn a title into a URL slug: lowercase words joined by dashes.

    Accented letters fold to their plain letter ("é" -> "e").

    With ``max_length``, the slug is at most that many characters, cut at
    a dash so no word is split. If the first word alone is longer than
    ``max_length``, that word is cut to ``max_length``.
    """
    decomposed = unicodedata.normalize("NFKD", title)
    plain = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    words = re.findall(r"[a-z0-9]+", plain.lower())
    slug = "-".join(words)
    if max_length is None or len(slug) <= max_length:
        return slug
    if len(words[0]) > max_length:
        return words[0][:max_length]
    kept = []
    for word in words:
        if len("-".join(kept + [word])) > max_length:
            break
        kept.append(word)
    return "-".join(kept)


def unslugify(slug: str) -> str:
    """Turn a slug back into a title with each word capitalised.

    Splits on dashes, drops empty pieces, uppercases the first character
    of each piece and lowercases the rest ("3d" stays "3d"), then joins
    the pieces with single spaces: "hello-world" -> "Hello World".

    The result can differ from the original title: accents, punctuation
    and capitals that slugify dropped can't come back, so
    unslugify(slugify("Café, Déjà Vu!")) is "Cafe Deja Vu".
    """
    return " ".join(word.capitalize() for word in slug.split("-") if word)
