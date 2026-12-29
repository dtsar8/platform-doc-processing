import re

def normalize_document(title: str, content: str) -> dict:
    """Normalize an incoming document: collapse whitespace, derive a stable slug."""
    clean_title = " ".join(title.split()).strip()
    clean_content = " ".join(content.split()).strip()
    slug = re.sub(r"[^a-z0-9]+", "-", clean_title.lower()).strip("-")
    return {
        "title": clean_title,
        "normalized_text": clean_content,
        "slug": slug,
        "word_count": len(clean_content.split()) if clean_content else 0,
    }
