# Replaying the examples

Both games and reviews are fictional. The examples show closed records. The optional demo reconstructs earlier snapshots in memory and runs tiny deterministic models. These are contract tests for the example data. They do not render a game or exercise engine code.

## kite

“Fix Quit clipping without changing controls.” Read [the map](examples/kite/docs/game/GAME.md) and the [note](examples/kite/docs/game/tracks/t-11.md#change) at k4. Match R-PAUSE. The panel defines the expected inset, and current identifies the defect. No input change, so skip controls. At 320 px the old right edge was 310 px against a 308 px limit. Moving the label origin left by 12 px passes four width and scale combinations. The model checks horizontal bounds for the widest label and a focus tuple only. Ivo accepts the scoped fix. Mira updates [current](examples/kite/docs/game/context/ui-ux.md#current), preserving the old sample and intent, then closes T-11.

## reef

“Resume T-42 after exact payment was approved.” Start from [GAME](examples/reef/docs/game/GAME.md) and the register. At r7 only [C1](examples/reef/docs/game/tracks/t-42/checkpoint.md#cp-one) exists. Read the spec and [P2](examples/reef/docs/game/tracks/t-42/plan.md#repair). Confirm the baseline matches. The price change activates air. Unchanged cues keep the bank closed. Reproduction shows two writers. Add R-CONTACT for the contact callback, confirm scope and avoid scanning all world sections.

At r8 launch owns the only debit. Run both lanes and compare with A1 and A2. Paz reviews six outcomes and the exclusions. Sol and Dee promote the [movement result](examples/reef/docs/game/context/gameplay/dash.md#current) and [new price](examples/reef/docs/game/context/progression-economy.md#air), replacing the old three-unit price. Keep the failed trace in [history](examples/reef/docs/game/tracks/t-42/checkpoint.md#latest). Verify wording and close in the register. A later session can read the current rule without reopening the track.

## release

“Package a desktop release bank.” Use R-PACK, the bundle procedure, bank manifest and triggered smoke protocol. A preview skips smoke. The final movement-only case skips the ordinary price link when no tuning change is requested.

## measurement

UTF-8 bytes of selected Markdown versus all Markdown in the same reconstructed fixture, including workflow, history available then and unrelated systems. Counts cover the task lookup through any expansion, excluding later review and promotion. AGENTS.md is at root. Other paths below are relative to docs/game. A header is the content preceding the first H2. Whole files include headers. The script loads all bytes to compute denominators and omitted sections. These figures measure selected context, not physical reads or model tokens.

## narrow-lookups

The separate lookup test takes literal task phrases from outside the router. It reads AGENTS and GAME, then only the matching section. The legacy “Pause layout or focus” now selects ui-ux.md. The test asserts exact destinations and every file opened. Run it even with no registry available. It covers direct, unconditional choices with all optional triggers off. The full replay below additionally measures the tracked cases, dependency expansion and conditional packaging.

~~~

Layout / kite
  AGENTS.md (641 B)
  GAME.md (729 B)
  tracks/index.md#tracks (119 B)
  tracks/t-11.md (333 B)
  context/ui-ux.md#pause (259 B)
  context/ui-ux.md#current (55 B)
Skipped: context/brief.md [header], context/brief.md#vision, context/brief.md#pillars, context/brief.md#guidelines, context/brief.md#constraints, context/gameplay.md [header], context/gameplay.md#lift, context/gameplay.md#controls, context/ui-ux.md [header], context/ui-ux.md#observations, context/workflow.md [header], context/workflow.md#setup, context/workflow.md#route, context/workflow.md#create, context/workflow.md#execute, context/workflow.md#review, context/workflow.md#promote, context/workflow.md#reopen, context/workflow.md#maintenance, context/workflow.md#ownership, tracks/index.md [header]
PASS 2136 / 10203 bytes
k5 PASS 320 1
k5 PASS 320 1.25
k5 PASS 640 1
k5 PASS 640 1.25
r7 repro (4, 95, ['launch', 'contact'])

Resume through trace expansion / reef
  AGENTS.md (641 B)
  GAME.md (1196 B)
  tracks/index.md#tracks (124 B)
  tracks/t-42/spec.md (691 B)
  tracks/t-42/checkpoint.md#latest (314 B)
  tracks/t-42/plan.md#repair (215 B)
  context/workflow.md#execute (930 B)
  context/gameplay.md#select (306 B)
  context/gameplay/dash.md#intent (316 B)
  context/testing-playtests.md#dash (256 B)
  context/level-design.md#collision (142 B)
  context/progression-economy.md#air (128 B)
  context/level-design.md#contact (166 B)
  context/gameplay/dash.md#current (63 B)
Skipped: context/architecture-pipeline.md [header], context/architecture-pipeline.md#shaders, context/audio.md [header], context/audio.md#bank, context/audio.md#music, context/brief.md [header], context/brief.md#vision, context/brief.md#pillars, context/brief.md#guidelines, context/brief.md#constraints, context/gameplay/dash.md [header], context/gameplay/dash.md#observations, context/gameplay/float.md [header], context/gameplay/float.md#intent, context/gameplay.md [header], context/level-design.md [header], context/level-design.md#spawn, context/progression-economy.md [header], context/progression-economy.md#rewards, context/release.md [header], context/release.md#bundle, context/testing-playtests.md [header], context/testing-playtests.md#smoke, context/testing-playtests.md#observations, context/workflow.md [header], context/workflow.md#setup, context/workflow.md#route, context/workflow.md#create, context/workflow.md#review, context/workflow.md#promote, context/workflow.md#reopen, context/workflow.md#maintenance, context/workflow.md#ownership, tracks/index.md [header], tracks/t-42/checkpoint.md [header], tracks/t-42/plan.md [header], tracks/t-42/plan.md#baseline
PASS 5488 / 13797 bytes
r8 PASS False 3 (3, 0, [])
r8 PASS False 4 (0, 300, ['launch'])
r8 PASS False 5 (1, 300, ['launch'])
r8 PASS True 3 (3, 0, [])
r8 PASS True 4 (0, 95, ['launch'])
r8 PASS True 5 (1, 95, ['launch'])

Release sound bank / reef
  AGENTS.md (641 B)
  GAME.md (1196 B)
  context/release.md#bundle (234 B)
  context/audio.md#bank (130 B)
  context/testing-playtests.md#smoke (181 B)
Skipped: context/architecture-pipeline.md [header], context/architecture-pipeline.md#shaders, context/audio.md [header], context/audio.md#music, context/brief.md [header], context/brief.md#vision, context/brief.md#pillars, context/brief.md#guidelines, context/brief.md#constraints, context/gameplay/dash.md [header], context/gameplay/dash.md#intent, context/gameplay/dash.md#current, context/gameplay/dash.md#observations, context/gameplay/float.md [header], context/gameplay/float.md#intent, context/gameplay.md [header], context/gameplay.md#select, context/level-design.md [header], context/level-design.md#collision, context/level-design.md#spawn, context/level-design.md#contact, context/progression-economy.md [header], context/progression-economy.md#air, context/progression-economy.md#rewards, context/release.md [header], context/testing-playtests.md [header], context/testing-playtests.md#dash, context/testing-playtests.md#observations, context/workflow.md [header], context/workflow.md#setup, context/workflow.md#route, context/workflow.md#create, context/workflow.md#execute, context/workflow.md#review, context/workflow.md#promote, context/workflow.md#reopen, context/workflow.md#maintenance, context/workflow.md#ownership, tracks/index.md [header], tracks/index.md#tracks, tracks/t-42/checkpoint.md [header], tracks/t-42/checkpoint.md#latest, tracks/t-42/plan.md [header], tracks/t-42/plan.md#baseline, tracks/t-42/plan.md#repair, tracks/t-42/spec.md [header], tracks/t-42/spec.md#proposal, tracks/t-42/spec.md#acceptance
PASS 2382 / 13797 bytes

Preview sound bank / reef
  AGENTS.md (641 B)
  GAME.md (1196 B)
  context/release.md#bundle (234 B)
  context/audio.md#bank (130 B)
Skipped: context/architecture-pipeline.md [header], context/architecture-pipeline.md#shaders, context/audio.md [header], context/audio.md#music, context/brief.md [header], context/brief.md#vision, context/brief.md#pillars, context/brief.md#guidelines, context/brief.md#constraints, context/gameplay/dash.md [header], context/gameplay/dash.md#intent, context/gameplay/dash.md#current, context/gameplay/dash.md#observations, context/gameplay/float.md [header], context/gameplay/float.md#intent, context/gameplay.md [header], context/gameplay.md#select, context/level-design.md [header], context/level-design.md#collision, context/level-design.md#spawn, context/level-design.md#contact, context/progression-economy.md [header], context/progression-economy.md#air, context/progression-economy.md#rewards, context/release.md [header], context/testing-playtests.md [header], context/testing-playtests.md#dash, context/testing-playtests.md#smoke, context/testing-playtests.md#observations, context/workflow.md [header], context/workflow.md#setup, context/workflow.md#route, context/workflow.md#create, context/workflow.md#execute, context/workflow.md#review, context/workflow.md#promote, context/workflow.md#reopen, context/workflow.md#maintenance, context/workflow.md#ownership, tracks/index.md [header], tracks/index.md#tracks, tracks/t-42/checkpoint.md [header], tracks/t-42/checkpoint.md#latest, tracks/t-42/plan.md [header], tracks/t-42/plan.md#baseline, tracks/t-42/plan.md#repair, tracks/t-42/spec.md [header], tracks/t-42/spec.md#proposal, tracks/t-42/spec.md#acceptance
PASS 2201 / 13797 bytes

Movement only / reef
  AGENTS.md (641 B)
  GAME.md (1196 B)
  context/gameplay.md#select (306 B)
  context/gameplay/dash.md#intent (316 B)
  context/testing-playtests.md#dash (256 B)
  context/level-design.md#collision (142 B)
Skipped: context/architecture-pipeline.md [header], context/architecture-pipeline.md#shaders, context/audio.md [header], context/audio.md#bank, context/audio.md#music, context/brief.md [header], context/brief.md#vision, context/brief.md#pillars, context/brief.md#guidelines, context/brief.md#constraints, context/gameplay/dash.md [header], context/gameplay/dash.md#current, context/gameplay/dash.md#observations, context/gameplay/float.md [header], context/gameplay/float.md#intent, context/gameplay.md [header], context/level-design.md [header], context/level-design.md#spawn, context/level-design.md#contact, context/progression-economy.md [header], context/progression-economy.md#air, context/progression-economy.md#rewards, context/release.md [header], context/release.md#bundle, context/testing-playtests.md [header], context/testing-playtests.md#smoke, context/testing-playtests.md#observations, context/workflow.md [header], context/workflow.md#setup, context/workflow.md#route, context/workflow.md#create, context/workflow.md#execute, context/workflow.md#review, context/workflow.md#promote, context/workflow.md#reopen, context/workflow.md#maintenance, context/workflow.md#ownership, tracks/index.md [header], tracks/index.md#tracks, tracks/t-42/checkpoint.md [header], tracks/t-42/checkpoint.md#latest, tracks/t-42/plan.md [header], tracks/t-42/plan.md#baseline, tracks/t-42/plan.md#repair, tracks/t-42/spec.md [header], tracks/t-42/spec.md#proposal, tracks/t-42/spec.md#acceptance
PASS 2857 / 13797 bytes
~~~
