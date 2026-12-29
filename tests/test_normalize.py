import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from docapp.normalize import normalize_document

def test_normalize_collapses_and_slugs():
    out = normalize_document("  Invoice   2026-001 ", "Hello\n\t  World  ")
    assert out["title"] == "Invoice 2026-001"
    assert out["normalized_text"] == "Hello World"
    assert out["slug"] == "invoice-2026-001"
    assert out["word_count"] == 2

def test_empty_content():
    out = normalize_document("T", "   ")
    assert out["word_count"] == 0
    assert out["normalized_text"] == ""
