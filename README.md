# Game-kit

Universal Game Context v1.2

Portable Markdown for game teams. Start at [the map](starter/docs/game/GAME.md). No plugin, service, engine integration or scripts are required.

## copy-in

Copy only the contents of starter. Merge the lookup instruction into an existing AGENTS.md. For agents with another entry mechanism, point that mechanism at AGENTS.md. Keep kit documentation, tools, templates and examples outside the game.

~~~
project/
  AGENTS.md
  docs/game/
    GAME.md
    context/
      brief.md
      workflow.md
~~~

Day one uses these four files. Replace the brief prompts, first action and route keys with actual game information. Remove irrelevant prompts. Pick one register. Fill the existing tracker link in GAME or create a local index with the first track. On adoption keep existing sources in place and follow [setup](starter/docs/game/context/workflow.md#setup). Try one known task before extending coverage.

## optional

Create only populated modules. The following are possible additions under docs/game. The local index is omitted with an external tracker. A note can live entirely in an issue.

~~~
context/
  ui-ux.md
  gameplay.md
  gameplay/
    dash.md
  decisions/
    dec-07.md
tracks/
  index.md
  t-11.md
  t-42/
    spec.md
    plan.md
    checkpoint.md
~~~

For setup and migration only, use the [single domain registry](COVERAGE.md) to pick one contract. Replace FORM keys with permanent IDs and add a route. See the [directory example](examples/reef/docs/game/context/gameplay.md#select). For a small request use [one note](templates/note.md). Otherwise adapt [spec](templates/track/spec.md), [plan](templates/track/plan.md) and [checkpoint](templates/track/checkpoint.md) together. Use [decision](templates/decision.md) for consequential rulings, replacing the sample links. Follow the [working agreement](starter/docs/game/context/workflow.md).

## conductor

| Source | Game adaptation |
| --- | --- |
| [Overview](https://github.com/gemini-cli-extensions/conductor/blob/main/README.md) | Keep durable context distinct from a proposed change. Plain links replace launch commands. |
| [Setup](https://github.com/gemini-cli-extensions/conductor/blob/main/skills/conductor-setup/SKILL.md) | Map product, guidelines, stack and process to a game brief and workflow. Adopt one real contract at a time. |
| [New track](https://github.com/gemini-cli-extensions/conductor/blob/main/skills/conductor-new-track/SKILL.md) | Agree on scope, then phase the plan. Use one register and allow a note for tiny changes. |
| [Implement](https://github.com/gemini-cli-extensions/conductor/blob/main/skills/conductor-implement/SKILL.md) | Resume from evidence, review the result and synchronize only verified owner sections. |

Selective reads depend on maintaining routes and exposing hidden dependencies during testing. A short brief reduces setup work. Split it as ownership changes. Scripted replays exercise explicit route choices. Humans or agents still interpret intent.

## validation

See [measured examples](DEMO.md). Optional Python 3.8+ standard library commands from this directory follow.

~~~
python3 tools/check.py .
python3 tools/check.py starter
python3 tools/test_check.py
python3 tools/demo.py
python3 tools/lookup.py
~~~

For a live project check its documentation root and verify the root pointer, or run the checker at the project root if all Markdown follows this grammar. Choose one ID namespace per run. The negative test intentionally prints four errors and exits successfully only after detecting all four.

The checker scans lowercase .md files under the supplied root, including templates. Use one project per check. It recognizes simple inline local Markdown links, H2 slugs, standalone ID lines and route keys in column one. Use triple tilde fences for ignored samples. It skips web and mail links. Reference links, renderer-specific slugs, nested parentheses, inline code exclusions and arbitrary Markdown are outside its grammar. It cannot verify ownership, semantic completeness, engine paths or build results.

## registry-check

Running check.py on the full kit also validates registry rows, templates, example owner paths, route phrases and the four starter files. No owner list lives in the script. Running it on an isolated project checks links, IDs and anchors without requiring COVERAGE.md. See [the shipped tree](TREE.md) for the actual layout. The direct lookup probes run with the registry absent in the isolated validation copy.

The direct probes measure selected UTF-8 bytes in the closed example trees, including both entry files. The full replay reconstructs earlier snapshots, so its totals differ.
