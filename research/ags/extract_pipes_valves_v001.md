# Standards handbook, extraction pass 1: pipes and valves (v001)

**Date:** 2026-12-01. **Not for publication** (same rule as the map: our own words and our own tables, with page
citations; no text or drawings from the book). Pages are PDF pages; printed page = PDF page − 19.
**Pages read at reading size (170 dpi), all eleven:** 153, 455, 457, 458, 460, 463, 506, 507, 508, 509, 510.
**Data files:** `valve_tool/book_gate_valve_envelope.csv`, `valve_tool/pipe_sizes.csv`.
**Check:** `valve_tool/valve_book_compare.py` (exit 0).

**Marks:** `[read]` = read from the page; `[inferred]` = my reading of an unlabelled item; `[web]` = from a web
source, not the book; `[mine]` = my application to the tool.

## 1. Gate valve table (PDF 463, fig. 13.44) `[read]`
Ten sizes, 2 to 12 inch (including 3-1/2 and 5), five columns A to E. **The page has no key drawing for the
letters.** `[inferred]`:
- A = end to end and B = flange diameter. Both equal the valve catalog exactly at every shared size (checked).
- C = height closed, D = height open, E = handwheel diameter. E equals the manufacturer's handwheel at 4, 6, 8 and
  10 inch (12 inch: book 18, manufacturer 16). D − C is 0.9 to 1.75 inch more than the nominal size at every row,
  which fits a rising stem lifting a gate clear of the bore.
- Against the one manufacturer's sheet: closed height differs by 0.2 to 2.4 inch, open height by 0.4 to 1.7 inch.
  They are different valves, so neither is wrong. The book gives what the catalog lacked: **2, 2-1/2 and 3 inch**.

## 2. Other valve types (PDF 463, figs. 13.45 to 13.48) `[read]`
Section drawings with part names and overall ranges only, no size tables.

| Type | Overall range given | Parts named |
|---|---|---|
| Globe valve | handwheel 3 to 8 in; height from centre line to wheel 4-1/2 to 12 in | handwheel, stem, bonnet, body, seat disk |
| Ball check | length 8 to 20 in typical; height 4 to 16 in typical | cap, ball, body, seat |
| Lift check | no dimensions | cap, disk, body seat ring, body |
| Swing check | no dimensions; drawn flanged with a bolted bonnet | bonnet, seat ring, disk, body |
| Ball valve, two-piece and three-piece | length 2-3/4 to 5-1/2 in; height from centre line to handle 1-1/2 to 3 in | handle, stem, body, ball, seat ring, body end piece, O-ring seal |
| Shock absorber on a branch tee | body about 3 in wide; 4 to 9 in above the pipe | compression chamber, bellows |

`[mine]` The swing check is the shape of the check bodies in the reference photo: flanged body, bolted cover on top.
The ball and globe ranges are for small threaded valves, not the 4 inch and larger fire-line sizes.

## 3. Steel pipe (PDF 153, fig. 7.20) `[read]`
Outside diameter and three inside diameters (standard, extra-strong, double-extra-strong), 1/8 to 12 inch. The
outside diameter is the same for all three weights; extra wall goes inward. The catalog's eight steel outside
diameters all match this table (checked). `pipe_sizes.csv` carries outside and standard inside diameter for 2 to 12
inch, so open pipe ends can have a true wall.

## 4. Ductile iron pipe `[web]`, not in the book
Outside diameters 3.96, 4.80, 6.90, 9.05, 11.10, 13.20 inch for 3, 4, 6, 8, 10, 12 inch nominal (AWWA C151, as
tabulated by Wikipedia, Engineering ToolBox and a pipe research association design guide; the standard itself not
read). That is 0.3 to 0.45 inch larger than steel at the same nominal size. `[mine]` Underground mains and the riser
stubs that come out of the ground are usually ductile iron; flanged above-ground spools are commonly steel. The
flange is the same either way, so only the pipe barrel changes. A `PipeMaterial` menu can pick the column.

## 5. Order of parts on a water service (PDF 455, fig. 13.21 and text) `[read]`
Main → corporation cock at the main (if required) → curb valve near the property line → water meter (in a pit
outside with a shutoff, or inside) → through the wall in a watertight sleeve → building shutoff → backflow preventer
(if required) → building piping. A strainer may sit before the meter.

Four preventer types: air gap; reduced-pressure zone (high hazard, discharges water, placed as near the main as
practical); double check valve (common on fire protection supplies; discharges nothing); vacuum breaker.

`[mine]` The reference photo shows two check bodies between two OS&Y gate valves, with test cocks and no relief
port. That is a double check assembly, which the book names as the usual fire-line type.

## 6. Reduced-pressure preventer above ground (PDF 460, fig. 13.36) `[read]`
Drawn in a heated enclosure with a cover: riser up from the main, shutoff valve, preventer body with a relief
discharge below it, shutoff valve, riser down to the building; a drain in the enclosure floor. Two minimums are
dimensioned: **30 inch** and **18 inch**. `[inferred]` 30 inch is the pipe centre line above the slab and 18 inch is
the relief discharge above the slab; the leaders are small and this should be re-read before it becomes a default.
No preventer body sizes.

## 7. Fire protection risers (PDF 506 to 510) `[read]`
- **Dry pipe riser, bottom to top** (506): water supply → check valve → OS&Y gate valve → dry pipe valve → riser →
  cross main → branch lines. The fire department connection joins through its own check valve. Main drain and local
  alarm at the valve; the valve set sits in a heated enclosure. An inspector's test connection at the far end.
- **Preaction riser** (507): water supply → check valve → OS&Y gate valve → preaction valve → riser; the fire
  department connection joins above the preaction valve through a check valve.
- **Sprinkler connection off a standpipe** (508): tee from the riser → valve → water flow indicator → sprinkler main,
  with a test connection and a 1-1/4 inch union down to a drain riser beside the standpipe.
- **Wall fire department connection** (508): **18 to 48 inch above grade**; two angled inlets on a wall plate; pipe
  through the wall to an elbow and flange inside; a ball drip valve at the low point with a pipe to outside. Inlet
  sizes: 1-1/2 inch residential, 2-1/2 inch most buildings, 4 to 5 inch very large buildings. Street side, visible,
  hose run to the pumper no more than 100 ft.
- **Fire pump train, in order** (509): break tank → suction OS&Y gate valve → reducer → pump (gauge each side, air
  release on top) → increaser → casing relief valve → check valve → test tee → butterfly valve → system. A small
  parallel line: gate valve → jockey pump → check valve → gate valve. A test loop from the tee: butterfly valve →
  flow meter → butterfly valve → back to supply. Each standpipe riser has a control valve and a 2 inch drain at its
  base and hose valves up its height.
- **Hose valves** (510): 2-1/2 inch outlets at standpipes; valves about 5 ft 6 in above the floor.

## 8. What this gives the valve tool `[mine]`
- **Assembly presets as ordered lists**, the same shape as a moulding grammar row: double check fire line, RPZ in an
  enclosure, dry pipe riser, preaction riser, pump train, wall fire department connection. Each is a list of part
  names along a centre line; the assembler places them end to end by catalog length.
- **Parts still needed, by how often they appear in those lists:** OS&Y gate valve (drafted), swing check body, tee,
  elbow, reducer, butterfly valve, flange pair with bolts (in the draft), fire department connection inlet body.
- **Still missing everywhere:** end-to-end lengths for check valves, butterfly valves, tees, elbows and reducers at
  4 to 12 inch; preventer body sizes; tie rods; test cocks; tamper switches. These need manufacturer sheets or the
  fitting standards, as the map predicted.
- **Not used:** pages 457 and 458 are fixture pipe sizes and drain slopes (plumbing inside a building). One fact
  worth keeping for roofs and site: drain pitch is at least 1/4 inch per foot for 3 inch and smaller, 1/8 inch per
  foot for 4 inch and larger.
