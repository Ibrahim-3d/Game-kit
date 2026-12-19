"""Reconstruct in-flight Markdown in memory, route it and test synthetic models."""
from pathlib import Path
import posixpath
import re

root = Path(__file__).resolve().parents[1] / "examples"

def require(value, message):
    if not value:
        raise ValueError(message)

def snapshot(game):
    folder = root / game
    docs = {p.relative_to(folder).as_posix().replace("docs/game/", "", 1): p.read_bytes().decode()
            for p in sorted(folder.rglob("*.md"))}
    docs["tracks/index.md"] = docs["tracks/index.md"].replace("| closed |", "| active |")
    if game == "kite":
        docs["tracks/t-11.md"] = docs["tracks/t-11.md"].split("## record")[0].rstrip()+"\n"
        docs["context/ui-ux.md"] = re.sub(r"^k5 fixture.*$", "k4 at 320 × 180 clips Quit at 125% text.",
                                         docs["context/ui-ux.md"], flags=re.M)
    else:
        key = "tracks/t-42/checkpoint.md"
        docs[key] = "# T-42\n\n## latest\n\n" + docs[key].split("## cp-one\n\n")[1]
        key = "context/progression-economy.md"
        docs[key] = re.sub(r"## current.*?## rewards", "## rewards", docs[key], flags=re.S).replace(
            "price to 4", "price to 3").replace("3, 4 and 5", "2, 3 and 4")
        key = "context/gameplay/dash.md"
        docs[key] = re.sub(r"^r8 fixture.*$", "r7 charged twice on a wall hit in movement/Burst.",
                           docs[key], flags=re.M)
        docs = {k:v.replace("· r8", "· r7") for k,v in docs.items()}
    return docs

def report(game, title, track, routes, flags, extra, expected):
    docs = snapshot(game)
    parts = {}
    for name, raw in docs.items():
        for part in re.split(r"(?m)(?=^## )", raw):
            key = name + ("#" + part.splitlines()[0][3:] if part.startswith("## ") else "")
            parts[key] = part
    reads = ["AGENTS.md", "GAME.md"] + track
    def visit(source, key, child=None):
        row, = [line for line in parts[source].splitlines() if line.startswith("| "+key+" |")]
        _, _, first, required, conditional = [s.strip() for s in row.strip("|").split("|")]
        for cell in [first, required] + conditional.split(","):
            if cell.strip().startswith("if "):
                condition, cell = cell.strip()[3:].split(" → ")
                if condition not in flags:
                    continue
            for dest in re.findall(r"\]\(([^)]+)\)", cell):
                ref = posixpath.normpath(posixpath.join(posixpath.dirname(source), dest))
                if ref not in reads:
                    reads.append(ref)
                    if ref.endswith("#select"):
                        visit(ref, child)
    for route in routes:
        visit("GAME.md#routes", *route)
    reads.extend(extra)
    require(reads[2+len(track):] == expected.split(), str(reads))
    print("\n"+title+" / "+game)
    size = 0
    for ref in reads:
        count = len((docs[ref] if "#" not in ref else parts[ref]).encode())
        size += count
        print(f"  {ref} ({count} B)")
    skipped = [k if "#" in k else k+" [header]" for k in parts
               if k not in reads and k.split("#")[0] not in reads]
    print("Skipped:", ", ".join(skipped))
    print(f"PASS {size} / {sum(len(s.encode()) for s in docs.values())} bytes")

def ui(width, scale, fixed):
    # Synthetic right edge of the widest label in logical pixels.
    left = 188 if fixed else 200
    return left + 88*scale <= width-12, ("Resume", "Quit")

def burst(air, wall, fixed):
    price = 4 if fixed else 3
    writers = []
    travel = 0
    moving = False
    for press in range(2):
        if moving or air < price:
            continue
        moving = True
        air -= price
        writers.append("launch")
        travel = 300
    if moving and wall:
        travel = 100-5
        if not fixed:
            air -= price
            writers.append("contact")
    return air, travel, writers

def page(game, name):
    return (root/game/"docs/game"/name).read_text(encoding="utf8")

reg = ["tracks/index.md#tracks"]
report("kite","Layout",reg+["tracks/t-11.md"],[("R-PAUSE",)],[],
       ["context/ui-ux.md#current"],"context/ui-ux.md#pause context/ui-ux.md#current")
require(not ui(320,1.25,False)[0],"expected k4 overflow")
for w in (320,640):
    for scale in (1,1.25):
        require(ui(w,scale,True)==(True,("Resume","Quit")),"bounds or focus")
        print("k5 PASS",w,scale)
require("k5 fixture bounds pass" in page("kite","context/ui-ux.md"),"missing promotion")
tr = reg+["tracks/t-42/spec.md","tracks/t-42/checkpoint.md#latest",
          "tracks/t-42/plan.md#repair","context/workflow.md#execute"]
baseline = burst(10,True,False)
print("r7 repro",baseline)
require(baseline[2]==["launch","contact"],"second writer not reproduced")
routes = [("R-MOVE","R-DASH"),("R-CONTACT",)]
selected = "context/gameplay.md#select context/gameplay/dash.md#intent context/testing-playtests.md#dash context/level-design.md#collision "
report("reef","Resume through trace expansion",tr,routes,["cost changes"],
       ["context/gameplay/dash.md#current"],selected+"context/progression-economy.md#air context/level-design.md#contact context/gameplay/dash.md#current")
for wall in (False,True):
    for start, end in [(3,3),(4,0),(5,1)]:
        result = burst(start,wall,True)
        require(result==(end,0 if start==3 else (95 if wall else 300),
                         [] if start==3 else ["launch"]),"A1/A2")
        print("r8 PASS",wall,start,result)
require("price to 4 whole units" in page("reef","context/progression-economy.md") and
        "r8 fixture charges once" in page("reef","context/gameplay/dash.md"),"missing promotion")
for game in ("reef","kite"):
    require("| closed |" in page(game,"tracks/index.md"),"open register")
report("reef","Release sound bank",[],[("R-PACK",)],["release"],[],
       "context/release.md#bundle context/audio.md#bank context/testing-playtests.md#smoke")
report("reef","Preview sound bank",[],[("R-PACK",)],[],[],
       "context/release.md#bundle context/audio.md#bank")
report("reef","Movement only",[],[("R-MOVE","R-DASH")],[],[],selected.strip())
