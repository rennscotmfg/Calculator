# Backlog

Work top to bottom, one item per pull request. Reorder, edit or delete items freely; the scheduled task always takes the first unticked one. Tick an item (`- [x]`) with the version that delivered it.

## 1. Drill type: carbide, cobalt or HSS
- [ ] Drill, tap and ream gets a drill type choice. Today every speed is for coolant-fed carbide, which would burn an HSS or cobalt jobber drill.
  - **Research:** published speed and feed charts for HSS and cobalt (HSCO) jobber drills by material and diameter (Guhring, OSG, Dormer, Precision Twist Drill, Chicago-Latrobe), and whether the Irwin depth slowdown and peck cycles differ for them.
  - **Done when:** each type has its own SFM and feed per rev by material and diameter, carbide results are unchanged, and Chamfer and Bolt holes use the same choice where they drill.
  - **Tabs:** tap (and ch, bolt if they drill).

## 2. End mill roughing, HEM and finishing on tool makers' data
- [ ] Roughing, HEM, semi-finishing, wall, floor and thin-wall finishing still use Harvey's general chart times an operation factor, which runs 2–3× slow in steel. Rebuild them on tool makers' own side-milling and finishing data, as slotting (v5.6) and helical boring (v5.5) were.
  - **Research:** Helical HSV-4/HEV-5 roughing and finishing columns, Kennametal HARVI I TE side milling, Mitsubishi and OSG side-milling rows, for all 19 materials; HEM chip and speed factors.
  - **Done when:** each operation has sourced speed, chip and engagement for every material, with a Careful/Standard/Aggressive pace like slotting; the Tool importer's calculator fill picks up the new data automatically.
  - **Tabs:** em, hm (and cmp if it uses the end mill data).

## 3. One Machine setting
- [ ] Max spindle speed, max feed and spindle power sit under More options on the indexable tab, yet every tab uses them. Move them to one Machine setting beside the material picker, saved with the setup.
  - **Needs the shop:** which machines to offer as presets (e.g. Haas VF-2: 8,100 rpm, 30 hp) and whether a lathe gets its own limits. Ask in the pull request before building presets.
  - **Done when:** every tab honours the setting, results are unchanged while it's blank, and slot and helical notes stop guessing 8,100 rpm / 30 hp once it's set.
  - **Tabs:** all.

## 4. Tap H-limit recommendation
- [ ] For a tapped hole, recommend the tap's H-limit from the thread class, cut or form tap, material and plating, with the pitch diameter band it produces against the class limits.
  - **Research:** tap makers' H-limit tables (OSG, Emuge, Guhring, Greenfield) and the ASME B1.1 class 2B/3B pitch diameter limits.
  - **Tabs:** tap.

## 5. Hole patterns and bolt circles
- [ ] A new Holes tab that lists X/Y coordinates for a bolt circle (count, diameter, start angle) and a rectangular grid, with a drawing. No G-code.
  - **Tabs:** new tab only.

## 6. Boring bar overhang (lathe)
- [ ] Overhang limits and speed/feed cuts by bar type (steel, carbide, damped) and L/D, with a chatter warning.
  - **Research:** Sandvik, Kennametal and Iscar boring bar overhang guidance.
  - **Tabs:** new or tr.

## 7. Thread limits and three-wire measurement
- [ ] Inspection tab for a thread's major, pitch and minor limits by class, and the over-wires measurement with the best wire size.
  - **Research:** ASME B1.1 limits and the three-wire formula (with its source).
  - **Tabs:** new tab only.

## 8. General hole and shaft fits
- [ ] ISO 286 and ANSI B4.1 fits beyond the dowel fits that exist today: hole and shaft limits, clearance or interference.
  - **Tabs:** new tab or tap's dowel section.

## 9. Job sheet
- [ ] Collect several operations (from any tabs) into one sheet for a part and print them together.
  - **Needs the shop:** what a sheet should hold and look like. Ask before building.

## 10. Simulator: necked and oversize-shank tools
- [ ] The deflection simulator assumes the shank is the cutting diameter. Model reduced-neck tools and tools with a bigger shank.
  - **Tabs:** em.
