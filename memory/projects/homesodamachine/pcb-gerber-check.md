---
name: pcb-gerber-check
description: "Checking a tscircuit board's Gerbers independently of its own scorecard — which venv has shapely, the Gerber subset the exporter writes, where the layers sit"
metadata:
  node_type: memory
  type: reference
  originSessionId: 5aa8d693-a6b3-46fa-9728-2cfb33484482
  modified: 2026-11-29T04:59:23.815Z
---

A board folder's `out/<board>.gerbers.zip` holds `F_Cu.gbr`, `B_Cu.gbr`, mask, paste and silk layers, `Edge_Cuts.gbr`, `drill.drl`, plus `bom.csv` and `pick_and_place.csv`: the same set that gets uploaded to JLCPCB.

The exporter (circuit-json-to-gerber) writes a small Gerber subset: round and rectangular apertures, `G36`/`G37` regions, `%LPD%`/`%LPC%` polarity, `D01`/`D02`/`D03`, coordinates in mm × 10⁶. A copper pour is one dark rectangle followed by clear-polarity cutouts, then the pads and traces drawn dark again. About 150 lines of Python rebuild each layer as polygons.

`tools/cad-venv/bin/python3` has shapely, numpy, scipy and PIL. `tools/pcb-venv` has numpy, PIL and matplotlib, without shapely. `gerbv` is not installed.

With shapely: union the dark shapes, subtract the clear ones, split into islands, join top and bottom islands at each drill hit, then list which pads share an island. That gives the nets as built in copper and the clearance between them, with no reliance on the board's own checks.

The paste layer flashes the fiducials as well as the pads. The bottom silkscreen is a mirrored copy of the top legend, written on purpose by `hardware/pcb/pcba/render-board.ts`.

As of 2026-11-28, on the reed stick (`hardware/pcb/reed-stick`).
