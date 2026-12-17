"""Build the demo pages from the data files and src/template.html.

Also checks that every extracted value is backed by an exact, non-overlapping
quote from its interview transcript, and that every field and group exists.
"""
import json
import pathlib
import sys

root = pathlib.Path(__file__).parent
PAGES = [
    ("data/demo-data.json", "index.html"),
    ("data/timor-leste.json", "timor-leste.html"),
]
tpl = (root / "src/template.html").read_text(encoding="utf-8")

failed = False
for data_path, out_path in PAGES:
    data = json.loads((root / data_path).read_text(encoding="utf-8"))
    problems = []
    for place in data["sites"] + data["absences"]:
        for iv in place["interviews"]:
            if iv["profile"].get("group") not in data["groups"]:
                problems.append(f'{iv["id"]}: unknown group {iv["profile"].get("group")}')
            spans = []
            for e in iv["extracted"]:
                if e["field"] not in data["fields"]:
                    problems.append(f'{iv["id"]}: unknown field {e["field"]}')
                at = iv["text"].find(e["quote"])
                if at < 0:
                    problems.append(f'{iv["id"]}: quote for "{e["field"]}" not found in transcript')
                    continue
                spans.append((at, at + len(e["quote"]), e["field"]))
            spans.sort()
            for a, b in zip(spans, spans[1:]):
                if b[0] < a[1]:
                    problems.append(f'{iv["id"]}: quotes for "{a[2]}" and "{b[2]}" overlap')
    if problems:
        failed = True
        print(f"{data_path}:\n  " + "\n  ".join(problems))
        continue
    title = data["meta"]["title"] + " — " + data["meta"]["tag"]
    html = tpl.replace("/*DATA*/", json.dumps(data, ensure_ascii=False)).replace("/*TITLE*/", title)
    (root / out_path).write_text(html, encoding="utf-8")
    n = sum(len(p["interviews"]) for p in data["sites"] + data["absences"])
    print(f"built {out_path}: {n} interviews, all quotes verified")

sys.exit(1 if failed else 0)
