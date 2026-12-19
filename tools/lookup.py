"""Direct lookup probes. No setup files or registry needed."""
from pathlib import Path
import re

base = Path(__file__).resolve().parents[1] / "examples"

def lookup(game, phrase, expected):
    project = base / game
    opened = []
    def read(path, section=None):
        opened.append(path)
        with (project/path).open(encoding="utf8") as stream:
            if section is None:
                return stream.read()
            result = []
            for line in stream:
                if line.startswith("## "):
                    if result:
                        break
                    if line.strip() != "## "+section:
                        continue
                if result or line.startswith("## "):
                    result.append(line)
            if not result:
                raise ValueError(section)
            return "".join(result)
    entry = read("AGENTS.md")
    game_path, = re.findall(r"\[GAME\]\(([^)]+)\)", entry)
    table = read(game_path)
    rows = [line.strip("|").split("|") for line in table.splitlines() if line.startswith("| R-")]
    row, = [cells for cells in rows if phrase.casefold() in cells[1].strip().casefold().split(" / ")]
    if row[3].strip() != "—":
        raise ValueError("probe requires a direct route")
    target, = re.findall(r"\]\(([^)]+)\)", row[2])
    path, slug = target.split("#")
    if target != expected or slug == "select":
        raise ValueError(target)
    body = read("docs/game/"+path,slug)
    if opened != ["AGENTS.md","docs/game/GAME.md","docs/game/"+expected.split("#")[0]]:
        raise ValueError(opened)
    count = len((entry+table+body).encode())
    total = sum(p.stat().st_size for p in project.rglob("*.md"))
    print(f"PASS {game} / {phrase} -> {target} / {count} of {total} bytes")
    print("Opened only:", ", ".join(opened))

lookup("kite","Pause layout or focus","context/ui-ux.md#pause")
lookup("kite","Change lift or landing","context/gameplay.md#lift")
lookup("reef","Tune air only","context/progression-economy.md#air")
lookup("reef","Remix music","context/audio.md#music")
lookup("reef","Rebuild shader cache","context/architecture-pipeline.md#shaders")
