# Domain registry · v1.2

This is the single registry for kit authors, migration and validation. Keep it outside the game. During setup choose only relevant tasks and add their local phrases and owner links to GAME. During play or production work use those routes directly. Never generate a complete project inventory from this table.

## migration

The second column maps v1.1 stems, including former fixture names. Append .md to file stems. Move each fact once. When splitting media, retain the old ID on one successor and give the other a new ID. Redirect each old fragment to the appropriate owner. Move motion children under gameplay/ and use gameplay.md as their selector. Preserve historical IDs and issue keys. Update paths, trigger cells and incoming evidence links together. Remove obsolete route rows after replaying both old and new phrases.

One fact has one owner. An “Elsewhere” link below opens a template for authors. In a project link the actual owning section instead. A handoff describes coordination, never an automatic read. Do not create online-services.md in an offline project.

## game-design

| Owner file and template | v1.1 | Steward | Owns | Elsewhere | Common task phrases | Concrete handoff | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [gameplay.md](templates/domains/gameplay.md#intent) | mechanics, flight, motion/index | Gameplay design | Core loop, actions, controls, timing and rules | [Jump poses](templates/domains/art-animation.md#intent) | change lift or landing, adjust jump timing | Send the takeoff event to animation for pose alignment | Replay inputs at transition boundaries |
| [characters-ai.md](templates/domains/characters-ai.md#intent) | actors | Character design | Playable characters, enemies, NPC abilities and behavior | [Enemy placement](templates/domains/level-design.md#intent) | change patrol behavior, tune NPC attack | Give the encounter designer the sentry detection arc | Trace perception and cooldown transitions |
| [level-design.md](templates/domains/level-design.md#intent) | levels, world | Level design | Maps, encounters, placement and pacing | [Enemy behavior](templates/domains/characters-ai.md#intent) | move a spawn, space out waves | Place a guard by linking its patrol contract | Replay entry, defeat and reload |
| [progression-economy.md](templates/domains/progression-economy.md#intent) | economy, balance | Systems design | Unlocks, currency, rewards, tuning and difficulty curves | [Action execution](templates/domains/gameplay.md#intent) | tune air only, rebalance rewards | Give burst logic the canonical price link | Probe below, at and above a gate |
| [narrative.md](templates/domains/narrative.md#intent) | story | Writing | Story, lore, dialogue and beats | [Translated strings](templates/domains/localization.md#intent) | rewrite dialogue, change a story beat | Supply speaker context and stable line keys to translators | Traverse all branches and replay flags |

## player-experience

| Owner file and template | v1.1 | Steward | Owns | Elsewhere | Common task phrases | Concrete handoff | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [ui-ux.md](templates/domains/ui-ux.md#intent) | hud, ui | Interaction design | HUD, menus, onboarding presentation, feedback and interaction patterns | [Subtitle requirements](templates/domains/accessibility.md#intent) | pause layout or focus, move HUD labels | Build the subtitle panel against the linked readability rule | Check focus, bounds and feedback timing |
| [art-animation.md](templates/domains/art-animation.md#intent) | media (visual) | Art direction | Visual direction, models, sprites, animation and VFX | [Jump timing](templates/domains/gameplay.md#intent) | retime jump poses, change particle color | Fit jump poses to the gameplay takeoff event | Scrub poses against recorded action events |
| [audio.md](templates/domains/audio.md#intent) | media (sound) | Audio lead | Music, effects, voice, cues and mix | [Asset import settings](templates/domains/architecture-pipeline.md#intent) | remix music, trim voice lines | Supply loop points for the bank importer | Audition transitions and muted cues |
| [accessibility.md](templates/domains/accessibility.md#intent) | access | Accessibility lead | Accommodations, remapping, subtitle and readability requirements | [Panel rendering](templates/domains/ui-ux.md#intent) | require captions, support remapping | Give UI the minimum caption scale and contrast test | Complete a critical path with each accommodation |
| [localization.md](templates/domains/localization.md#intent) | locale | Localization lead | Languages, translation, locale rules and fallbacks | [Source dialogue](templates/domains/narrative.md#intent) | fix plural forms, translate an NPC line | Flag an ambiguous pronoun for the writer | Check pseudo-locales, direction and missing keys |

## technology-and-shipping

| Owner file and template | v1.1 | Steward | Owns | Elsewhere | Common task phrases | Concrete handoff | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [architecture-pipeline.md](templates/domains/architecture-pipeline.md#intent) | pipeline, build (tooling) | Technical lead | Engine structure, tools, asset import and build authoring workflow | [Distribution packaging](templates/domains/release.md#intent) | change importer, rebuild shader cache | Give release a reproducible artifact and manifest | Rebuild cleanly and compare manifests |
| [save-data.md](templates/domains/save-data.md#intent) | saves | Persistence lead | Persistence, schema, migration and recovery | [Online account identity](templates/domains/online-services.md#intent) | migrate saves, restore a slot | For cloud saves hand the service owner the schema version | Interrupt a write and load a prior version |
| [performance.md](templates/domains/performance.md#intent) | performance | Engine team | Frame, memory and loading budgets and profiling | [Content placement](templates/domains/level-design.md#intent) | profile load time, reduce memory | Send a measured hotspot to the encounter owner | Compare fixed captures on target hardware |
| [testing-playtests.md](templates/domains/testing-playtests.md#intent) | playtest, qa | QA lead | Plans, playtest findings and regression checks | [Release gates](templates/domains/release.md#intent) | run a regression, summarize playtest | Send the measured smoke result to release for sign-off | Repeat the control and document uncertainty |
| [release.md](templates/domains/release.md#intent) | release, build (packaging) | Release lead | Supported platforms, packaging, storefront requirements and gates | [Build authoring tools](templates/domains/architecture-pipeline.md#intent) | package sound banks, check storefront | Report a missing artifact to the build tool owner | Install, upgrade and rehearse rollback |
| [online-services.md](templates/domains/online-services.md#intent) | new in v1.2 | Services lead | Multiplayer, accounts, backends and live operations | [Local save migrations](templates/domains/save-data.md#intent) | reconnect a session, reconcile accounts | Request a migration contract before syncing a new slot version | Simulate disconnect, retry and duplicate delivery |
