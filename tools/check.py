"""Check the v1 Markdown subset. Python 3.8+, standard library."""
from pathlib import Path
import re
import sys

def check(root):
    root = root.resolve()
    docs = {}
    ids = {}
    errors = []
    links = []
    for p in sorted(root.rglob("*.md")):
        if root not in p.resolve().parents:
            errors.append(f"outside root {p}")
            continue
        anchors = docs[p] = set()
        fenced = False
        for n, line in enumerate(p.read_text(encoding="utf8").splitlines(), 1):
            at = f"{p.relative_to(root)}:{n}"
            if line.startswith("~~~"):
                fenced = not fenced
                continue
            if fenced:
                continue
            if line.startswith("## "):
                slug = line[3:].strip()
                if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", slug):
                    errors.append(f"{at} invalid anchor {slug}")
                if slug in anchors:
                    errors.append(f"{at} duplicate anchor {slug}")
                anchors.add(slug)
            key = re.match(r"^(?:ID: *|\| *(?=R-))([^|]*)", line)
            if key:
                k = key[1].strip()
                if not re.fullmatch("[A-Z][A-Z0-9-]*", k):
                    errors.append(f"{at} invalid ID {k}")
                if k in ids:
                    errors.append(f"{at} duplicate ID {k} first at {ids[k]}")
                ids[k] = at
            for dest in re.findall(r"\[[^\]]*\]\(([^)]*)\)", line):
                if not re.match(r"(https?://|mailto:)", dest):
                    links.append((at, p, dest))
    for at, p, dest in links:
        path, sep, slug = dest.partition("#")
        q = (p.parent / path).resolve() if path else p
        if not dest or Path(path).is_absolute() or root not in q.parents or not q.is_file():
            errors.append(f"{at} broken link {dest}")
        elif sep and slug not in docs.get(q, set()):
            errors.append(f"{at} missing anchor {dest}")
    registry = root / "COVERAGE.md"
    if registry.is_file() and (root/"templates/domains").is_dir():
        owners = {}
        for line in registry.read_text(encoding="utf8").splitlines():
            if not line.startswith("| ["):
                continue
            fields = [v.strip() for v in line.strip("|").split("|")]
            if len(fields)!=8 or not all(fields):
                errors.append("incomplete registry row "+line)
                continue
            match = re.fullmatch(r"\[([a-z0-9]+(?:-[a-z0-9]+)*)\.md\]\(templates/domains/\1\.md#intent\)",fields[0])
            if not match or match[1] in owners:
                errors.append("invalid or duplicate owner "+fields[0])
                continue
            owners[match[1]] = fields[5].casefold().split(", ")
        if not owners or set(owners)!={p.stem for p in (root/"templates/domains").glob("*.md")}:
            errors.append("registry/template mismatch")
        starter = {p.relative_to(root/"starter").as_posix() for p in (root/"starter").rglob("*") if p.is_file()}
        if starter != {"AGENTS.md","docs/game/GAME.md","docs/game/context/brief.md","docs/game/context/workflow.md"}:
            errors.append("unexpected starter layout")
        for project in [root/"starter", *(root/"examples").iterdir()]:
            game = project/"docs/game/GAME.md"
            folder = game.parent/"context"
            for page in folder.rglob("*.md"):
                rel = page.relative_to(folder)
                if str(rel) in ("workflow.md","brief.md"):
                    continue
                owner = rel.stem if len(rel.parts)==1 else rel.parts[0]
                if owner not in owners or not (folder/(owner+".md")).is_file() or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*",rel.stem):
                    errors.append("unregistered context path "+str(rel))
            for line in game.read_text(encoding="utf8").splitlines():
                if not line.startswith("| R-"):
                    continue
                cols = line.strip("|").split("|")
                dest = re.search(r"\]\(context/([^.#/]+)\.md#",cols[2])
                if not dest or dest[1] not in [*owners,"brief","workflow"]:
                    errors.append("invalid first target "+line)
                    continue
                for phrase in cols[1].strip().casefold().split(" / "):
                    for owner, phrases in owners.items():
                        if phrase in phrases and dest[1]!=owner:
                            errors.append("misrouted phrase "+phrase)
        print(f"Registry: {len(owners)} owners checked against templates and project routes")
    if not docs:
        errors.append("no Markdown files")
    print(f"{root.name}: {len(docs)} pages, {len(ids)} IDs, {len(links)} local links, {len(errors)} errors")
    for e in errors:
        print(e)
    return errors

if __name__ == "__main__":
    sys.exit(bool(check(Path(sys.argv[1] if len(sys.argv)>1 else "."))))
