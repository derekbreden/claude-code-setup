---
name: garage-valve-making-in-flight
description: "Derek's valve making (2026-11-18/19): the Codex balanced concept and the Fable direct head valve drawn beside it, his answers, the CNC lathe survey; which valve the concept keeps is undecided"
metadata:
  node_type: memory
  type: project
  originSessionId: 54a74a3f-cb45-4b4d-a1fc-a52351cd0876
  modified: 2026-11-28T08:03:35.828Z
---

State on 2026-11-19. Which valve the pull-out concept keeps is not decided.

**Where it lives.**
- Codex task "Explore pull-off soda gun faucet", thread `01a1ed7e-b58c-7822-a3a8-02d52c2bd570` (`jsonl2md.py export-codex-session` gives its dialogue). Its concept, with a pressure-balanced valve, is `hardware/faucet-layout/pullout-concept/` (`concept.rs`, `custom-valve-design.json`, README). Its mold and bonding-fixture pictures are in `~/.codex/visualizations/2026/11/18/<thread id>/`.
- The one-moving-part valve a Claude session (Fable, "Garage valve manufacturing") drew on 2026-11-19 is `hardware/faucet-layout/pullout-concept/direct-valve/` (commit `8181d8ead`): `direct_valve.rs` is the sandbox example `faucet-direct-valve`, with a README, `direct-valve-design.json`, `fit-review.json` and five models listed under HSM-0002 in `hardware/ledger/materials.json`. It imports the head from the concept's exported `docked-above-counter.step`, so `concept.rs` runs first.

**Derek's words.** In the Codex thread:
- "Fizzes and spurts out and goes flat, right?" The shutoff moved into the head.
- "I'm not interested in a prototype ... the most of what's possible is what I'd like to be aiming for right away anyways."
- "I don't mind iteration - iteration on things we can order quickly or buy machines for ourselves like lathe CNCed parts - but I do mind iteration on things like injection molds."
- "Extra manual labor is not really even a consideration at this scale ... not until scale much much much much further from where we are right now."
- "I don't want generic "here's how this might work" - I want "here's how it would specifically work and be manufactured/assembled in our case.""

To the Claude session: "I'm interested in manufacturing valves in my garage." Then, answering its questions on 2026-11-19:
- One valve or the machine's valves generally: "Start of making our own."
- A lathe: "I am interested in Lathe. I am interested in a CNC Lathe."
- A fixed-rate on/off pour: "It is. I've found a lot of things work better ... when I use full blast on the existing prototype. When I've had guests use it, I've told them to press the lever all the way for this reason. I think one rate is right for us." (Recorded in the concept's `physical-context.json`.)
- "Draw it here"

**What the Claude session told him. Its reasoning, not his decision.** The concept valve is sized for the pressure in its JSON, several times the machine's (`hardware/assembly/pressure-vessel.md`, `calibration_inputs.rs`); at the machine's pressure the balancing has no job, and the two sliding seals' friction looks about the size of the closing spring (unmeasured). The direct valve's pull is a one-loop magnetic estimate, not a field solution. Open in its README: where the supply pressure is shed ahead of the seat, the outlet's shape, corrosion and life tests, the stock tube's size, a bench pull test.

**CNC lathe survey, read on maker sites 2026-11-19.**
- Tormach 8L: base lathe listed "In Stock" on tormach.com's configurator, with packages above it; runs on a 115 V 15 A outlet, 5C spindle nose, single-point threading, enclosure and quick-change tool post standard. Whether a manual collet drawbar comes with it was not found.
- Tormach 15L Slant-PRO: retired. 15LX: in stock, needs a 230 V 30 A L6-30 circuit.
- Sherline: suspended new orders 2026-10-19 while selling the business. Taig TAIGTurn: sold new, light. LittleMachineShop sells no CNC lathe. SYIL L2 quote only. Haas TL-1 built to order.
- Haas Desktop Lathe, read on haascnc.com 2026-11-19 after Derek asked of it: "An option for us for that project under any configuration of it?" The page says "Designed to cut brass, plastics, and machinable wax" (the manual: plastics and wax), "7 Weeks - Built to Order", 110 VAC 15 A, 19 mm max cutting diameter. Spindle, 6-station turret and 63 mm manual 3-jaw chuck have no alternatives; the optional items are software and electrical. A side session told him no, because six of the seven turned pieces are stainless: its reasoning, not his decision.
- Not sourced: small-bore boring and internal threading tools, magnetic stainless bar, the thin-wall tube.
- On the 15LX's circuit Derek answered: "I'm okay putting in a circuit for this - probably a good idea anyways." Read again that day on tormach.com: the 15LX base, gang-tool and turret lathes each listed "In Stock" (turret with gang plate expected late December), gang tooling on half-inch shanks, turret on three-quarter-inch, closed-loop servos, a lower top spindle speed than the 8L. The 8L's page offers no gang plate or turret: every tool change is by hand at its quick-change post. The Claude session then recommended the 15LX gang-tool lathe for making the machine's valves and the 8L only for developing one; which he buys was not decided.
- Derek then asked the side session for the whole range: "Forget the buying rule - I feel like there is a range of things I'm missing here - please tell me what the other options are." Its answer (transcript fd6674c4) covers hobby lathes, the 8L, the 15LX, the Haas CL-1 (new, read on haascnc.com: 5C spindle to 6,000 rpm, 1 in. bar, 220 V single-phase 16 A, "2 Weeks - Built to Order"), used small-part gang lathes (Haas OL-1, Omniturn GT-75, Hardinge GT27), toolroom lathes, a Tormach 1100MX with RapidTurn, Swiss-type, a manual Hardinge HLV-H, conversions and ordered parts. Used prices there are dealer asks from search, listings unopened. Its reasoning, not his decision: the CL-1 is the new machine made for parts this size.
- Asked next for the conversion path that fits "us", given the weld rotator and PGFun positioner, the side session recommended converting the electronics, not the mechanics: a used OmniTurn GT-75 (5C air closer, gang plate, spindle encoder; service manual online) re-brained with LinuxCNC on a Mesa card, a single-phase-input VFD, and programs written from direct_valve.rs's radius/station profiles through G71/G70/G76. Its reasoning, not his decision.

**Acetal and a tabletop CNC, 2026-11-20.** After the Codex thread gave its balanced valve two sliding seal glands, Derek wrote there: "That is different. We may or may not need to go in another direction entirely. In addition to unglued elastomer, I need to add another constraint. I'd like to get a tabletop CNC for machining acetal. I'd like to see how much of a valve like this we can get away with using acetal for." Codex answered for its drawn valve (an acetal outlet insert, steel kept elsewhere). He then put the same request to a fresh Codex task ("Reassess machined acetal for valve", thread `01a1fc15`) and to a Claude session, to compare them: "'In the current valve' is not what I am asking for. I would like a re-assessment of how much of a role machined acetal could play (or other similar sub-$10k garage technologies) in the manufacture of an electronic valve for a slim tethered faucet tip." He asked the Claude session not to read that Codex task's words to him.
- What the Claude session told him. Its reasoning, not his decision: lay the direct valve out with an acetal pressure tube, so the body, seat insert and bobbin are turned acetal, the plunger and pole are the only machined metal (magnetic stainless, ordered), and the yoke is stock steel tube with flat-cut collars. By the direct valve's own magnetic method, an 0.8 mm acetal wall gives about half the pull per ampere-turn of the thin stainless tube: roughly double the kick and about 3 W to hold. Nothing was drawn in the repo. The calculation (`acetal_valve_calc.py`) and a section drawing were scratchpad files of session 81e82ce8, which a reboot clears.
- Read on haascnc.com 2026-11-20: Desktop Lathe $7,495, "Designed to cut brass, plastics, and machinable wax", X 69 mm, Z 70 mm, max cutting diameter 19 mm, 6-station turret, 3,000 rpm, "8 Available", "6 Weeks - Built to Order". Desktop Mill $7,495, "plastics and machinable wax", ER11 at 15,000 rpm, one tool, 152 x 254 x 76 mm.
- From helpers' reading that day, not rechecked: Taig TAIGTurn CNC lathes $2,995–$3,895 on taigtools.com; no new machine under $10k both turns and mills; no bought cartridge or operator gives a 2.5 mm orifice at the relief pressure inside 16 mm; McMaster stocks no 430F rod, only 416 ground rod and pins; acetal makers rate weak acids "limited" and Kegland reports acetal push-fit fittings cracking from sanitiser residue. The carbonator's own soda outlet elbow is acetal (`bom.md`).

**FDM instead of the lathe, 2026-11-27.** Derek asked (session 645cb4b2) about the limits of "something like" Lounsweer POM filament (B0GQZPFTD8, $25.99/kg, 3.1★ from 4, reviews say it won't stick) or igus iglidur i151 (food-compliant tribo-filament, 35 MPa printed flat, 1.4 % max water, 65 °C, $72.10/750 g, "Delivery time on request") "printed FDM instead of CND lathe" for the valves. What Claude told him, its reasoning, not his decision: no wetted part of the `acetal-valve/` cartridge prints. Its fits (0.03 mm piston, 0.055 mm stem guide, 0.07 mm O-ring squeeze, 0.26 mm bead radius, Ø0.96 drilling) sit under the PET-GF fit allowances (0.15 seat, 0.25 slide), loop seams cross O-rings, and the PETG reservoir's watertight record is still water at no pressure. Printing fits dry parts, fit models and shop fixtures.

**SLS, 2026-11-28.** His follow-up: "So, SLS for electronic valve parts? Or no?" What Claude told him, its reasoning, not his decision: no for any part that seals, slides or touches the soda, because SLS fits sit in PET-GF's range. SLS fixes seams and walls, not fits. Read on formlabs.com that day:
- Fuse 1+ SLS: mating-part clearance 0.2 mm for features under 20 mm² (0.4 mm above); holes under 1.0 mm may close; pins under 0.8 mm may break; vertical walls 0.6 mm.
- SLS Nylon 12 Ra: 5.8–11.5 µm, best-part to worst-part average; 2.33 µm vapor-smoothed. Precise holes come from reaming an undersized pilot.
- O-ring-sealed SLS enclosures are called watertight; the Nylon 12 GF ones imploded at 1,304 psi average.
- Fuse 1+ 30W starter package $25,797; about $50,000 for the whole setup.
- Form 4 SLA: ±0.15 % with a ±0.02 mm lower limit on 1–30 mm features (Grey V5); 0.5 mm holes; best-part Ra 4.3 µm; no Formlabs resin food safe without extra steps.

Claude placed printed valve parts in a design like the Nov 9 membrane manifold for the flavor lines, whose prints stay dry.

**SLA materials and food contact, 2026-11-28.** He asked what plastics SLA prints and whether any are used in food-safe parts. In his words, acetal on a CNC lathe "is still sounding like the best plan we have from where I am sitting, but I would like to more fully explore and understand the other paths here". Found that day:
- SLA resins are acrylate-family photopolymers that cure into crosslinked plastics. Formlabs's resins "comparable to" ABS, PP and HDPE are not those plastics.
- Silicone 40A cures to pure silicone; it has a skin-contact rating and no food rating was found.
- Alumina 4N fires to alumina: it shrinks 21.8 % in XY and 26 % in Z, fires at 1,500–1,600 °C and takes days.
- The one resin found sold with a food-contact claim is Henkel Loctite 3D IND3785 Low Migration on Stratasys Origin DLP printers. It cites EU 10/2011 and 21 CFR 177.1010 for short-term dry contact, under a validated workflow.
- Formlabs's printed-mold injection white paper lists POM among the plastics shot into Rigid 10K molds. One case study held ±0.02–0.05 mm on small features. In another, a printed mold cost $200 against $10–15k for metal.

What Claude told him, its reasoning, not his decision: machined acetal is the only path that gives a food-contact plastic and finished fits in one step. The nearest alternative is acetal molded in printed molds, which still needs the fits cut and means iterating on molds.

**Silicone, 2026-11-28.** Claude had listed Silicone 40A as the same polymer as food-grade silicone, with no food rating found, then dropped it after counting it out of the rigid parts. Derek's replies:
- "Umm ... so that's exactly what I was asking for, no?"
- On the wetted-surface test as the bar, rather than a listing: "This is still true."

Found that day:
- Silicone 40A is pure silicone with no acrylate; the cure is not disclosed.
- Properties: Shore 40A, 5.0–5.5 MPa tensile, 230 % elongation, 12 kN/m tear, over 500,000 notched Ross flex cycles, −25 to 125 °C.
- Printing: 0.3 mm features, 0.7 mm unsupported walls. Wash in 20 % n-butyl acetate and 80 % IPA, then post-cure 45 min in 60 °C water.
- Rated for skin contact. $349/L; the Form 4 is from $2,625.
- Marco's O-ring chart gives CO2 permeation of 2000 for silicone against 85 for EPDM (10⁻⁸ units, no temperature given).

What Claude told him, its reasoning, not his decision: silicone can be every wetted part of a pinch or membrane valve, printed or cast from Smooth-SIL 940 in SLA molds, and that could take the lathe out. Still open: solenoid force and stroke inside the grip, holding pressure, CO2, and compression set.

On CO2 lost through silicone in the tip, he wrote: "We have an entire gooseneck that's flat right now - I am not overly concerned with that sort of CO2 loss." He then asked: "Okay, so we still need a material for the rigid parts, and nothing in SLA has them?" Claude's answer, its reasoning: in a silicone pinch valve the rigid parts stay dry, so they need stiffness and creep resistance, not a food rating. The soda would touch only silicone and bought fittings.

**Silicone diaphragm head valve, 2026-11-28.** Derek asked: "I'd like a 3D visualization of this proposal please, like a complete artifact that is a proposed inline electronic valve with silicone wet and PET-GF dry, that fits in the faucet tip compactly inline with the existing soda tube". Commit `66297b39f` adds `hardware/faucet-layout/pullout-concept/silicone-valve/` (sandbox example `faucet-silicone-valve`, README, seven views in `materials.json`).

Claude's reasoning, not his decision:
- **Why a diaphragm, not a pinch.** The Ledex 195200-237's force table (Peerless PDF, readable only in Chrome) gives about 4.1 N at 0.75 mm on its intermittent rating, but only about 1 N at 2.5 mm. A pinch valve needs about 4 mm of travel.
- **How the load stays small.** The supply comes up a centre port of 2.8 mm diameter, so pressure lifts the closed boss over the port area only: 1.85 N at 3 bar.
- **Numbers the program prints.** The spring closes at 4.4 N and holds to 5.5 bar. Opening needs 2.55 N against the 4.12 N available. Holding open is marginal on the continuous rating: 4.54 N needed against 4.59 N. About 1 bar is lost across the valve at 2 L/min.
- **Fit.** It takes the acetal valve's place, tube lane and solenoid position. The closest head parts are the grip at 0.05 mm, flavor line A at 0.18 mm and the display at 0.31 mm.
- **Untested.** Nothing has been made or measured.

**Found on the way.** His dictation writes the Beduan valves as "bedroom valves". `echo "solid: <name>" | hsm-pick link <model.step>` writes a `?find=` link to one named solid. `Plane::XY.revolve` of a radius/station polygon makes a turned part in one call. `hsm gap --scene <model>.step.mesh A B` wants `--scene` before the names. A new model listed in `materials.json` publishes on the next commit and shows on the site after that commit's Render deploy.

Related: [[codex-rollout-shows-the-work]], [[render-deploy-status]], [[what-the-site-draws]].
