"""i18n completeness: every UI language has exactly the same keys, and every key the page uses exists."""
import json
import re
from pathlib import Path

STATIC = Path(__file__).parent.parent / "app" / "static"
LANGS = ["ru", "en", "he"]
D = {l: json.loads((STATIC / "i18n" / f"{l}.json").read_text()) for l in LANGS}
HTML = (STATIC / "index.html").read_text()


def test_all_languages_have_identical_keys():
    assert D["ru"].keys() == D["en"].keys() == D["he"].keys()


def test_no_empty_translations():
    assert all(v.strip() for d in D.values() for v in d.values())


def test_hebrew_is_hebrew_and_russian_is_cyrillic():
    assert re.search(r"[\u0590-\u05FF]", D["he"]["go"]) and re.search(r"[а-яА-Я]", D["ru"]["go"])


def test_every_key_used_by_the_page_exists():
    used = set(re.findall(r'data-(?:i|ph)="(\w+)"', HTML)) | set(re.findall(r'\bt\("(\w+)"\)', HTML))
    used |= {"st_" + s for s in ["draft", "approved", "published", "failed"]}
    for lang, d in D.items():
        assert used <= d.keys(), (lang, used - d.keys())
