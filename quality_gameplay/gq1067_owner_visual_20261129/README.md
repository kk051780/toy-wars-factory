# GQ1067 / OWNER 2026-11-29 — visual-first gameplay P0

**Tracking:** [OWNER Studio feedback #1067](https://github.com/kk051780/toy-wars-factory/issues/1067); [art parent #372](https://github.com/kk051780/toy-wars-factory/issues/372); [RC sole writer #220](https://github.com/kk051780/toy-wars-factory/issues/220); [current policy #1011](https://github.com/kk051780/toy-wars-factory/issues/1011).

## Reproduced implementation (not merely art direction)

This patch is derived from the **actual selected official 69-source private Studio artifact** at formal RC `d72e324fc5b92f942367c12444e8a279e974754a`, [Actions run 46120228455](https://github.com/kk051780/toy-wars-factory/actions/runs/46120228455), artifact `15253183390` (download as `EGGRUMBLE_REAL69_RC_20261128.zip`). This repo branch stores a reproducible patch, **not an already-adopted official RC**.

Modified source owners (exactly 3/69):

1. `sources/ServerScriptService/EGGRUMBLE_SwarmCombat.luau`: fix neutral 3D overlapping at spawn AND chase. Original physical clearance filtered the `all` neutral folder and `CanCollide=false` bodies; it could not reject stacking. Actual existing live models now get distance clearance at spawn, deterministic side-step choices during pursuit, and low-Part facial expressions for eight original species. Existing `LIMIT=110`, neutral HP/speed/KO, roles and ownership remain.
2. `sources/ServerScriptService/GQ805_LobbyGuildShop.server.luau`: change the flat garage-like stick figure row into an original pitched-roof wood/stone guild store, readable `GUARDIAN SHOP` shop sign, brass counter, display shelves, **14** recognizable miniatures with expressive faces, boots/gloves, role-specific weapons/helmets, and **7** grounded nameplates rather than occluding overhead labels. The original **read-only** ProximityPrompt and catalogue client remain; no fabricated currency or purchase.
3. `sources/ServerScriptService/EGGRUMBLE_LobbyCastleModesPreview.server.luau`: TEAM and BR solid block portal props become invisible prompt anchors behind **walk-through stone-and-banner gate arches**, and active match castles receive parapets, crenellations, roofed towers, physical gate frames and heraldry. Existing castle shell collisions, siege prompts, HP and map locations remain unchanged.

No third-party assets, models or art are copied. The chosen visual direction is original *toy-fantasy siege*, using widely understandable silhouette, contrast, depth and signage conventions of popular Roblox experiences.

## Source reproduction / checks

The above GitHub Actions artifact ZIP is a **runtime input**, not committed into Git. In this directory:

```text
gq1067_owner_visual_20261129/
├── EGGRUMBLE_REAL69_RC_20261128.zip  (place at parent directory, NOT this directory)
├── sources/                         (extract original artifact's 69 sources here)
├── patch_visual.py
├── build_visual_candidate.py
└── verify_gq1067.py
```

1. Place official ZIP at `../EGGRUMBLE_REAL69_RC_20261128.zip` and extract `sources/**` from it into `./sources/**`.
2. Run `python patch_visual.py` on **exact pristine original sources**; this fails closed when expected preimage differs.
3. Run `python build_visual_candidate.py` to replace only those three script CDATA strings in the official `.rbxlx` without reserializing anything else.
4. Run `python verify_gq1067.py`.

Local checks: 5/5 Python static tests PASS; candidate Roblox XML parses, 69 scripts preserved, **66 untouched script sources byte-identical**, 3 changed, no newly authorized store/score/combat owner. Offline candidate Place: **1,604,053 B** (baseline **1,592,972 B**, +11,081 B); candidate SHA256 **`b7fd17e4aef0a8ff1eb226e9892ae0edfa55c353ac61ead14011d21c5c34ffdc`**. These are source/XML tests only; dynamic Luau/native, official same-HEAD Actions and Roblox Studio/Android visual acceptance are **NOT RUN** for the candidate.

**Rollback:** replace these three Source strings with the same three original files from the pinned official artifact, or use the unchanged official RC build. All other 66 script sources and the 69-source project routing remain as-is.

## Sole-writer formal RC handoff

**`SOURCE_LOCAL_CANDIDATE`; not `PREP_READY`, not `RC_INTEGRATED`**. Existing sole authenticated #220 writer and independent reviewer must, on a **fresh official HEAD** and valid current CLAIM/lease, select the 3 changes, regenerate the genuine 69-source lock and correct inverse with current baselines, run required native/Rojo/CI at the pinned proposed HEAD, then perform non-force CAS write. Check official `.rbxlx`, ZIP and HEAD before claiming integration. This draft PR must **NOT** be directly merged into the protected RC by an uncredentialed author. Studio appearance and original OWNER screenshot comparison pending next permitted Studio session; no publish/monetization.

Priority: owner P0; no further cosmetic micro-tweaks or new feature work should be counted as resolving #1067 until the actual game renders unstacked soldiers, a convincing SHOP and identifiable castles.
