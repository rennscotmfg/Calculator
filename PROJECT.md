# Rennscot MFG Machining Calculators — Project Notes

Current version: **v5.7.4** (November 30, 2026)
Shared page: https://claude.ai/artifact/2qRARSsYL8Z9EUxXCh7swh
In this repository the calculator is `index.html`. Releases are tagged in git (`v5.7.4` and on); the SharePoint copy is `index.html` from `main`, renamed `rennscot-machining-calculators-v<version>.html`.

## What it is

The Rennscot MFG machining calculator is a single, self-contained HTML file. It has no server, no install and no outside dependencies. Machinists, CNC programmers and the shop owner use it to get starting speeds, feeds, depths, cycles and checks for the jobs the shop runs, mostly in inch units, on Haas VF-class 40-taper mills and the shop's lathes.

It runs in two ways from the same file:

| | Local copy (SharePoint download) | Shared page in Claude |
|---|---|---|
| How it opens | Download the HTML and open it in Chrome or Edge | Open the claude.ai link |
| Save a setup | Saves a `.json` file to Downloads (or a Save dialog where the browser has one) | Saves through the Claude viewer, which asks first |
| Copy link to this setup | Works on the same computer only | Hidden; use the viewer's Share for the page, and Save/Open for setups |
| Tool importer download | Saves the `.xml` straight to Downloads | Saves a `.zip` holding the `.xml` |
| Claude reading a product page or chart | Not available (the button doesn't appear) | Available after the viewer grants permission |
| Light/dark | Follows the computer's setting | Follows the viewer's setting |

Setups travel between people as saved files (Save and Open, or drag a file onto the page). A setup holds every tab's inputs, the material and the open tab. The Tool importer keeps its own data (see below) and is not part of setup files.

## Layout

The header has the title, the **Tool importer** button with the hyperMILL logo beside it, and Open, Save, Print and the Inch | Metric switch. The Inch | Metric switch sets feeds and speeds; threads, drills, pins and bolts keep their own size systems. Under the header is the material picker (ISO group chips and a list of 19 materials), then the tab bar. On a phone the tab bar becomes one drop-down list. The footer has the screen layout switch (Auto, Regular, Wide, Phone), Copy link and the changelog.

Every result card follows the same pattern: the headline numbers, a drawing, warnings on the card, tips folded under the drawing, sources folded into one line, and a "How it's worked out" section that shows each formula with the numbers put in. Every speed and feed has a slider showing the recommended band, with a hint on when to push or back off. Fractions and mixed numbers work in any field (17/64, 1 1/2, 1-1/2, 3/8").

## Materials

| ISO | Materials |
|---|---|
| P | Mild steel (1018, A36, 1020); Carbon and alloy steel, 180–350 HB (1045, 4140, 4340); Tool steel, annealed (H13, D2, A2, O1); Pre-hardened and high-strength steel, 35–45 HRC |
| M | Austenitic stainless (303, 304, 316); Austenitic stainless, over 200 HB; Duplex stainless (2205); PH stainless (17-4, 15-5); Martensitic stainless (410, 416, 420, 440C) |
| K | Gray cast iron (Class 30, 40); Ductile iron (65-45-12, 80-55-06) |
| N | Aluminum, wrought (6061, 7075, 2024); Aluminum, cast (356, 380); Brass (yellow, red, high lead) |
| S | Titanium alloys (Ti-6Al-4V); Nickel alloys (Inconel 718, Waspaloy); Inconel 600 and 625, Monel |
| H | Hardened steel, 40–55 HRC; Hardened steel, 55–62 HRC |

## Tabs

| Group | Tab | What it does |
|---|---|---|
| Milling | Indexable milling feeds and speeds | Insert type (shoulder, 45° face, round, high-feed), chip thinning by lead angle and width, power, optional tool overhang slowdown (OSG), machine limits under More options |
| Milling | End mill feeds and speeds | Operations: roughing, slotting, HEM, semi-finishing, wall, floor and thin-wall finishing, helical bore milling. Power, deflection, long-reach slowdown, slot planner, deflection simulator |
| Milling | HFM vs end mill | Side-by-side removal rate of a high-feed mill against an end mill |
| Milling | Circular interpolation | Inside and outside feed correction, real width of cut from a starting hole |
| Milling | Ramping | Linear and helical ramp angles and feeds |
| Milling | Surface finish | Ball and bull nose scallop and effective diameter (IMCO method); face milling finish with wiper and parallel-land limits (Sandvik) |
| Holes | Drill, tap and ream | Tapped threads (class 2B/6H limits, thread %), Helicoil, plain drilled holes (peck cycles by material, depth slowdown, drill length, through holes), dowel and reamed holes (ASME B18.8.2, ISO 286 H7/P7/G7/F7) |
| Holes | Chamfer | Chamfer mill plunge (G82, dwell 2 revolutions) and chamfering along an edge, with effective diameter |
| Holes | Bolt holes | Clearance fits, counterbores, countersinks |
| Holes | Thread milling | Harvey single-form method: cutter size, radial passes, edge and center feed, direction for each hand and side |
| Lathe | Turning | Sandvik turning formulas, nose radius checks, coolant advice |
| Lathe | Grooving and parting | Haas cut-off speeds, feed by insert width, slow zone, stop point, reach check, power |
| Lathe | Thread turning | Passes by pitch, Sandvik infeed per pass, X diameters, lead angle and shim check |
| Inspection | True position | ASME Y14.5 position, MMC/LMC bonus, virtual condition, size and position drawings |
| (header) | Tool importer | hyperMILL tool-database export from a Helical or Harvey product page, with cutting data from the calculator |

## How the numbers are worked out

### General

**Power and torque** use Sandvik's specific cutting force, kc = kc1 × hm^−mc, at the average chip thickness for each material, with 80% machine efficiency. Turning uses its own kc1 and mc per material.

**End mill speeds and chip loads** for roughing, HEM and the finishing operations come from Harvey Tool's general machining guidelines for carbide end mills, multiplied by the operation's speed and chip factors. These charts are conservative for modern coated tools. Slotting and helical bore milling have been rebuilt on tool makers' own data (below); the other operations have not.

**Chip thinning** raises the feed per tooth when the width of cut is under half the diameter, so the real chip matches the target: fz = hex × 1 ÷ √(1 − (1 − 2·ae/D)²).

**Deflection** treats the end mill as a stepped cantilever: carbide shank, plus the fluted length at 0.8 × D (Kops and Vo). The side force is the cut's tangential force times cos² of the helix angle (Cadem, Autodesk). Limits are 0.001 in roughing, 0.0005 in semi-finishing and 0.0002 in finishing (CNCCookbook, citing tool makers), scaled down for cutters under 1/2 in.

**Long reach** follows OSG's VGM5-LN long-neck chart. Past 3 × D stickout, speed and feed rate drop to 75/60/50/45/40/35/30% at 4, 5, 6, 7, 8, 9 and 10 × D, with the axial depth capped to match. The chip per tooth stays the same.

### Slotting (v5.6)

Each material has its own slot data: speed for three paces, a slot chip load at 1/8, 1/4, 3/8, 1/2, 3/4 and 1 in, and a default and maximum depth per pass for a 4-flute tool. The main source is Helical Solutions' HSV-4 and HEV-5 slot rows, cross-checked against OSG AE-VMS, Mitsubishi VQ4MVM, Kennametal, Seco JS554, Walter Xill·tec, YG-1 X5070 and Harvey's hardened-steel chart. The 3/4 and 1 in chip loads are trimmed so a 30 hp spindle can drive them.

| Material | SFM careful / standard / aggressive | Chip at 1/2 in | Depth default / max (× D) | Flutes | Notes |
|---|---|---|---|---|---|
| Mild steel | 320 / 400 / 455 | 0.0027 | 0.75 / 1.0 | 4 | |
| Carbon and alloy steel | 280 / 350 / 390 | 0.0017 | 0.75 / 1.0 | 4 | Over 250 HB: about 300 SFM |
| Tool steel, annealed | 240 / 300 / 340 | 0.0017 | 0.5 / 1.0 | 4 | D2 about 250 SFM (estimate) |
| Pre-hardened steel | 210 / 260 / 340 | 0.0013 | 0.5 / 1.0 | 4 | Data row is 30–40 HRC |
| Austenitic stainless | 185 / 230 / 265 | 0.0017 | 0.75 / 1.0 | 4 | 316/321 about 200 SFM |
| Austenitic, over 200 HB | 150 / 190 / 225 | 0.0015 | 0.5 / 0.75 | 4–5 | Estimate; trochoidal for deep slots |
| Duplex (2205) | 130 / 160 / 230 | 0.0015 | 0.5 / 1.0 | 4 | 2507: about 120 SFM, 0.44 × D |
| PH stainless | 150 / 190 / 200 | 0.0012 | 0.5 / 1.0 | 4 | H900: about 145 SFM |
| Martensitic stainless | 225 / 280 / 300 | 0.0017 | 0.75 / 1.0 | 4 | 440C about 230 SFM (estimate) |
| Gray iron | 320 / 400 / 410 | 0.0027 | 0.75 / 1.0 | 4 | Dry with air, or flood |
| Ductile iron | 240 / 300 / 310 | 0.0018 | 0.75 / 1.0 | 4 | 80-55-06 about 270 SFM (estimate) |
| Aluminum, wrought | 1200 / 1500 / 2100 | 0.0032 | 1.0 / 1.5 | 2–3 | |
| Aluminum, cast | 800 / 1000 / 1400 | 0.0040 | 1.0 / 1.0 | 2–3 | High-silicon: coated or diamond |
| Brass | 640 / 800 / 1200 | 0.0033 | 1.0 / 1.25 | 2–3 | Other copper alloys slower |
| Titanium | 130 / 160 / 197 | 0.0016 | 0.5 / 1.0 | 4 | CP grade 2 about 250 SFM |
| Nickel alloys | 55 / 70 / 82 | 0.0011 | 0.3 / 0.5 | 4 | Trochoidal for deep slots |
| Inconel 600/625, Monel | 60 / 75 / 100 | 0.0012 | 0.3 / 0.5 | 4 | 625 data; Monel and 600 are estimates |
| Hardened 40–55 HRC | 145 / 180 / 262 | 0.0010 | 0.3 / 0.6 | 4–5 | Over 45 HRC, 0.15 × D |
| Hardened 55–62 HRC | 185 / 230 / 330 | 0.0015 | 0.05 / 0.05 | 2 or 4 | Shallow hard-milling passes; trochoidal for anything deeper |

The careful pace is 80% of the standard speed and chip. The aggressive pace uses the fastest published slot speed at the standard chip.

Flute rules: a 5-flute tool slots half as deep as a 4-flute (Helical HEV-5). Tools with 6 or more flutes get a warning that they're made for HEM, not slots. Aluminum and brass get a warning at 4 or more flutes.

The optional slot planner takes slot depth, length and open or closed ends. It splits the depth into equal passes no deeper than the axial depth and gives the cycle time. Open ends add one diameter to the path; closed ends with full-radius corners take one off. It also shows the time at the deepest allowed pass, and for a closed slot it adds a ramp in at the material's ordinary ramp angle, or suggests a pre-drill of 1.05–1.10 × D. Notes cover coolant, wall finishing for a held width, trochoidal milling for deep slots and tough materials, and machines over 8,100 rpm or 30 hp when no machine limits are entered.

### Helical bore milling (v5.5, gaps filled in v5.6)

Speed, chip and depth come from Mitsubishi's VQ4MVM chart (TOOL NEWS B197B-H, 2023). It is made for slotting, ramping and helical milling and has five material groups: steel and cast iron, pre-hardened and tool steel, stainless and titanium, PH stainless, and heat-resistant alloys. A full-width cut uses the chart's slot row. A pre-drilled hole that narrows the cut blends toward the side-milling row. The chip factor follows Mitsubishi's feed-by-ramp-angle table for each group and tool size. The speed holds full to 15° and drops to about 90% to 30° and 80% beyond, per Kennametal's helical tables.

Materials not on the chart:
- **Duplex:** uses the stainless row at 70% speed and 90% chip.
- **55–62 HRC:** uses the pre-hardened row with half the ramp feed, dropping no more than 0.05 × D per turn.
- **Aluminum and brass:** use the slot data above, with 70% feed while ramping.

All three are labeled as estimates on the card.

Helix angles are at the tool's center path. The Pace choice sets them: Careful, Standard, or Ramp-rated tool.

| Material group | Careful | Standard start | Standard max | Ramp-rated start / max |
|---|---|---|---|---|
| Steel and cast iron | 2° | 3° | 5° | 10° / 30° |
| Tool steel, pre-hardened | 1° | 2° | 5° | 5° / 10° |
| Austenitic and martensitic stainless | 1.5° | 2° | 4° | 5° / 15° |
| Titanium | 1.5° | 2° | 3° | 5° / 15° |
| Austenitic over 200 HB, duplex | 1.5° | 2° | 3° | 5° / 10° |
| PH stainless | 1.5° | 2° | 4° | 5° / 20° |
| Nickel alloys | 1° | 1° | 2° | 3° / 5° |
| Hardened 40–55 HRC | 1° | 1° | 3° | 3° / 10° |
| Hardened 55–62 HRC | 0.5° | 0.5° | 1.5° | 1.5° / 1.5° |
| Aluminum and brass, 2–3 flutes | 3° | 5° | 10° | 10° / 10° |
| Aluminum and brass, 4+ flutes | 2° | 3° | 5° | 5° / 5° |

A catalog max ramp angle, if entered, overrides the max. A pre-drill moves the start angle toward the max as less of the tool's end is cutting. The angle is also held so the drop per turn never exceeds the chart's slot depth.

If the pre-drill is bigger than the tool plus 0.02 in, there's no helix. The tool drops in and cuts full-depth circles on side-milling data.

The programmed feed is the edge feed × (bore − tool) ÷ bore. The real width of cut uses Sandvik's circle formula. Other checks:
- **Bore-to-tool ratio:** 1.15–1.9 (Kennametal).
- **Suggested tool:** about bore ÷ 1.8.
- **Bore depth:** checked against 1.25 × D, or 0.75 × D in tough metals.
- **Machine feed:** the feed a machine can hold on a small circle, at an assumed 0.1 g.

Example, 1/2 in 4-flute tool boring Ø1.000 × 0.750 from solid in alloy steel:

| Version | Speed | Feed | Helix | Time |
|---|---|---|---|---|
| Before v5.5 (general chart) | 955 rpm | F4.39 | 1.5° | 7.2 min |
| v5.5 and later (Standard pace) | 2521 rpm | F10.6 | 3° | 1.6 min |

### Drilling

- **Drill power, torque and thrust:** Kienzle, with a 140° point.
- **Peck cycles:** chosen by material.
- **Depth slowdown without through coolant (Irwin):** speed 1, 0.9, 0.8, 0.7, 0.625, 0.6 and feed 1, 0.9, 0.9, 0.8, 0.8, 0.8 at 2, 3, 4, 5, 6 and 8 × D.
- **Drill length guidance (own cutoffs):** stub to 3 × D, jobber to 8 × D, taper to 12 × D, extra-length beyond. A pilot hole is suggested past 12 × D (Guhring, Kennametal).
- **Through holes:** break out 0.04 in (1 mm) past full diameter, at half feed.
- **Drill data:** coolant-fed carbide only (see Gaps).

### Threads, dowels, chamfer, position

- **Tapped holes:** checked against class 2B/6H minor limits. Thread percentage by material comes from tap-maker research.
- **Dowel fits:**
  - Inch: ASME B18.8.2 (press = ream to nominal; slip +0.0005/+0.0010).
  - Metric: ISO 286 H7/P7/G7/F7 against an m6 pin.
  - Reamer stock: Kennametal.
- **Chamfer:** Harvey chamfer data, with a dwell of 2 revolutions (Machinery's Handbook).
- **Thread milling:** Harvey's single-form guide. It reproduces Harvey's own worked example: 9/16-12 in 17-4 with a 0.375 cutter at 150 SFM gives S1528, edge 3.12, center 1.04.
- **True position:** ASME Y14.5. TP = 2·√(ΔX² + ΔY²), plus the MMC/LMC bonus and virtual condition. Results are read to tenths.

### Lathe

- **Grooving and parting:** Haas cut-off speeds, and feed ≈ 0.04 × insert width (Cutting Tool Engineering). The slow zone covers the last 0.080 in at 25% feed, stopping 0.020 in before center (Sandvik). The reach warning is at 8–10 × width.
- **Thread turning:** Sandvik's infeed formula, depth after pass x = ap ÷ √(n − 1) × √φ. It reproduces Sandvik's own 1.5 mm pitch example.

### Deflection simulator (v5.3)

The simulator sits on the End mill tab. Sliders for stickout, axial depth, radial width and chip thickness redraw the bent tool, the stock it leaves on the wall, and a curve of bend against stickout. It reports the longest stickout and widest cut that stay inside the deflection limit. One button copies the values back to the setup. It uses the same beam model as the results card, so the two always agree.

## Tool importer (hyperMILL), v5.7

This page grew out of the separate hyperMILL Tool Importer and now lives inside the calculator. It turns a Helical or Harvey product page into a hyperMILL tool-database file (`omtdx` XML).

**Reading the tool.** Paste the page text (Ctrl+A, Ctrl+C on the product page) and press Read dimensions. It reads the cutter and shank diameters, length of cut, overall length, flutes, reach, neck, corner radius, profile, coating, EDP, brand and series. On the shared page, Ask Claude to read it does the same job with Claude, for pages the pattern reader misses. Sizes can be decimals, fractions or millimetres.

**The tool.** The tool is named with its ProShop Tool #, or its EDP if it isn't in ProShop. The comment is written automatically. ProShop names get a link to the ProShop tool page; other tools get "Brand EDP - Series". The drawing is to scale and shows the neck and the shank taper.

**Cutting data.** The file has one tecset per library material and purpose (Roughing, Semi Finishing, Finishing, Floor Finishing), plus hyperMILL's default tecset. hyperMILL works out rpm = SFM × 12 ÷ (π × D) and feed = IPT × flutes × rpm, with a 70% reduced feed.

**Fill from the calculator.** Each library material maps to one of the 19 calculator materials, for example ISO P Steel → carbon and alloy steel. Each purpose maps to an operation (Roughing → roughing, Semi Finishing → semi-finishing, Finishing → wall finishing; Floor Finishing starts as Skip). Every row is then worked out with the End mill tab's engine:
- the operation's data source;
- the shop's default width and depth of cut, or the operation's own window if those are blank;
- chip thinning;
- the long-reach slowdown for the stickout (default: reach or length of cut, plus 1/8 in).

A ball nose cutting shallower than its radius gets speed and chip load at the ring that is actually cutting (IMCO's method). Its SFM is written so hyperMILL's own formula lands on that rpm. Each tecset's plunge angle is the material's ordinary ramp angle. Rows you type or read from a chart are kept, and calculator rows update as the tool changes. In five spot checks the rows matched the End mill tab for the same tool and cut, to within 1 rpm.

**Chart reading.** On the shared page, Claude can read a screenshot or the text of the tool maker's Speeds & Feeds chart. Its rows map to library materials and purposes, and "Put these in the grid" places them.

**Library.** The tab starts with the library from the B774 sample export (Rennscot_Proshop_Library_ClaudeV3.db). Load any tool export from hyperMILL under Library, and the tab learns that database's materials, purposes, folder IDs and manufacturers.

**Storage and export.** The library, kept tools and the draft are kept in the browser, per page, so a library loaded in the old standalone importer has to be loaded again here. Several tools can go in one file (Add another tool). Download gives a `.xml` from a local copy, or a `.zip` from the shared page, and Copy XML copies the file text.

## Choices made without a published source

These values are the calculator's own and are labeled as such where they appear:

| Value | Where |
|---|---|
| Semi-finishing deflection limit 0.0005 in, and the small-diameter scaling of limits | End mill deflection |
| Drill length cutoffs 3/8/12 × D, through-hole breakout 0.04 in | Drilling |
| Half the turning speed for thread turning, and for parting materials not on the Haas chart | Lathe |
| Chip factor and helix blend with a pre-drill (0.75 into solid to 1.0 side milling, in the original helical model) | Helical bore |
| Machine acceleration of 0.1 g for the small-circle feed check | Helical bore |
| Duplex at 70% / 90% of stainless; 55–62 HRC at half ramp feed and 0.05 × D per turn; aluminum and brass ramping at 70% feed | Helical bore |
| Austenitic over 200 HB, D2, 440C, 80-55-06, Monel, Inconel 600, high-silicon aluminum, other brasses | Slotting notes and data |
| Default stickout of reach or length of cut plus 1/8 in | Tool importer |

The 10-32 H6 tap answer given during the project came from general knowledge and was not checked against a source.

## Version history

| Version | Date | Main changes |
|---|---|---|
| 3.x | to Nov 5, 2026 | Bolt holes tab, tap guide, thread % by material and class limits, version number and changelog, Download HTML |
| 4.0 | Nov 5–6 | Sandvik kc power, stepped-beam deflection, end mill operations, drilling power, dowels, circular interpolation correction, Copy link and Print; chatter chart removed |
| 5.0 | Nov 9 | Thread milling, true position, phone picker, small-chip precision fix, freeze fixes |
| 5.1 | Nov 9–10 | Save and Open, fractions in any field, Grooving and parting, Thread turning, renamed Machining calculators |
| 5.2 | Nov 10 | End mill long reach (OSG), deflection limits, drilling depth slowdown (Irwin), drill length, through holes, indexable overhang |
| 5.3 | Nov 12 | Deflection simulator |
| 5.4 | Nov 19 | Runs as a shared Claude page (viewer saving, theme, phone safe areas) |
| 5.5 | Nov 23 | Helical bore milling on Mitsubishi's chart, pace choice, circles for big pre-drills |
| 5.6 | Nov 23 | Slotting on tool makers' slot data for all 19 materials, slot planner, flute rules; helical gaps filled |
| 5.7 | Nov 30 | Tool importer (hyperMILL) with calculator fill |
| 5.7.1 | Nov 30 | Ask Claude made robust (older viewers, sizes as text, clear errors) |
| 5.7.2 | Nov 30 | Series name cleaned of link text and product description |
| 5.7.3 | Nov 30 | hyperMILL logo on the button |
| 5.7.4 | Nov 30 | Tool importer moved beside the title |

Each release is saved as a new file and earlier files are kept. Delivered files are `rennscot-milling-calculators.html` (v4.0), `rennscot-milling-calculators-v5.html` (v5.0) and `rennscot-machining-calculators-v5.1.html` through `-v5.7.4.html`.

## How releases are checked

`tests/run_tests.sh` runs every check in headless Chromium (Playwright). See `CLAUDE.md` for setup.

| Test | What it checks |
|---|---|
| `test_syntax.py` | The script parses; the page loads with no errors; the version number matches in every place |
| `test_anchors.py` | Published worked examples (Harvey thread milling, Sandvik thread turning, true position) and end mill reference values (roughing, slotting, helical bore) |
| `test_audit.py` | No duplicate or missing ids; every input labelled; save and reopen matches on every tab; phone width at 360 px; print; keyboard tabs; the Tool importer button and file-drop behaviour |
| `test_importer.py` | Page reading, calculator fill against the End mill tab, XML validity and hyperMILL's rpm/feed formulas, downloads, kept tools, library loading, Claude features against a stand-in viewer |
| `test_sweep.py` | Every tab and mode, all 19 materials, both unit systems: no NaN, undefined or Infinity on screen, no script errors |
| `test_compare.py` | Every tab's results match `main`, except tabs named with `--allow` |

The live Claude viewer can't be tested automatically; check the Claude features on the shared page by hand after a release that touches them.

## Known gaps and backlog

The working list is `BACKLOG.md`. The gaps behind it:

- **Drill speeds** are coolant-fed carbide only. An HSS or cobalt jobber drill would burn at these figures. A drill type choice with its own speeds is the highest-priority fix.
- **End mill roughing, HEM and finishing speeds** still use Harvey's general chart. Rebuilding them on tool makers' data, as slotting and helical boring were, would likely raise speeds 2–3× in steel. The Tool importer's roughing and finishing rows inherit the same gap.
- **Machine limits** (max rpm, feed, power) are under More options on the indexable tab, though every tab uses them. A single Machine setting would be clearer.
- **Tap H-limit recommendation** by class, cut or form tap, and plating.
- **Job sheet** that collects several operations for one part.
- **Coverage not built:**
  - Lathe: boring-bar overhang, G76.
  - Inspection: thread limits with three-wire measurement; general ISO 286 / ANSI B4.1 fits beyond dowels.
  - Hole pattern and bolt circle coordinates.
  - Quote and cost per part with tool life.
  - Trig and arc solver.
  - Tool library and machine profiles.
- **Simulator** assumes a full-diameter shank and models tool bend only, not a thin wall's own movement.
- **Long-reach depth caps** use OSG's VGM5-LN chart; other tool series weren't checked.
- **Unverified on the machine:** Monel, Inconel 600, D2, 440C, high-silicon aluminum and the hardened 55–62 HRC mapping should be test-cut at the careful pace before relying on them.
