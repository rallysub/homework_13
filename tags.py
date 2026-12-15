def normalize_tag(text):
    tag = text.strip()
    if not tag:
        raise ValueError("Tag must not be empty")
    return tag.lower()
