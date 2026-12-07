"""Builds content/seed/vocabulary.json from vocab/v*.txt (12 pipe-separated fields)."""
import json, pathlib
from collections import Counter
here = pathlib.Path(__file__).parent
KIND = {"w": "word", "fx": "fixed_expression", "ln": "linking", "co": "collocation", "cf": "confused", "id": "idiom"}
lst = lambda s: [x.strip() for x in s.split(";") if x.strip()]
out, seen = [], set()
for p in sorted(here.glob("v*.txt")):
    for n, line in enumerate(p.read_text().splitlines(), 1):
        if not line.strip() or line.startswith("#"): continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == 12, (p.name, n, len(f))
        term, k, cat, pos, level, pl, ex, epl, col, syn, ant, note = f
        assert ex.count("*") == 2, (p.name, n, term, "example needs *term*")
        assert level in ("A1", "A2"), (p.name, n)
        key = (term.lower(), KIND[k])
        if key in seen: raise SystemExit(f"duplicate {term}")
        seen.add(key)
        out.append(dict(term=term, kind=KIND[k], category=cat, pos=pos, ipa=None, level=level, translation_pl=pl, definition=None, example=ex, example_pl=epl,
                        collocations=lst(col), synonyms=lst(syn), antonyms=lst(ant), register="neutral", usage_note=note or None))
(here.parent / "seed" / "vocabulary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out), "words", dict(Counter(r["category"] for r in out)))
