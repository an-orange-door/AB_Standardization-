# valve_size_catalog.csv — where each column comes from

Read 2026-12-01. Inches throughout (the tools convert to metres at 0.0254).

| Column | Source | Status |
|---|---|---|
| `pipe_od_in` | Steel pipe outside diameter by nominal size. Architectural Graphic Standards, Student Ed. 12th, printed p. 134, fig. 7.20. | read from the page |
| `flange_od_in`, `bolt_circle_in`, `bolt_count`, `bolt_hole_in` | ASME B16.1 Class 125 cast iron flanges, as tabulated by two secondary sources that cite ASME B16.1-1998: engineeringtoolbox.com/ansi-cast-iron-flanges-d_297.html and amesweb.info/Piping/Class-125-Cast-Iron-Flanges-Dimensions-Chart.aspx | two sources agree at every size; the standard itself was not read |
| `flange_thk_in`, `bolt_dia_in` | amesweb.info only (same page) | one secondary source |
| `gv_end_to_end_in`, `gv_h_closed_in`, `gv_h_open_in`, `gv_handwheel_in`, `gv_turns` | AMERICAN Flow Control submittal GV11212, "4-12 in. Series 3500 Resilient Wedge Gate Valve, OS&Y", issued 8/1/2019. A = valve open, B = valve closed, both measured from the pipe centre line upward, tolerance 1/4 in. | read from the sheet; ONE manufacturer |

Cross-checks (run `valve_catalog_check.py`):
- Flange OD equals column B of the book's gate valve table (printed p. 444, fig. 13.44) at every size from 2 to 12.
- Gate valve end-to-end equals column A of that table at 4, 6, 8, 10 and 12.
- The book's handwheel column (E) differs from the manufacturer's at 8 in (12 vs 14) and 12 in (18 vs 16): handwheel size is a
  manufacturer choice, not a standard.

Open points:
- The catalog uses STEEL pipe outside diameters. Underground fire mains are often ductile iron, which has a larger
  outside diameter for the same nominal size. Not looked up.
- Sizes 2 to 3 have no OS&Y gate valve data here (the manufacturer's sheet starts at 4 in).
- One manufacturer. Other makers' heights will differ by a few per cent.
- The current edition of ASME B16.1 is later than the 1998 edition the secondary sources cite.

## Added 2026-12-01 evening
- `book_gate_valve_envelope.csv`: the handbook gate valve table (printed p.444, fig. 13.44), all ten sizes. Column
  letters have no key on the page; meanings inferred and cross-checked (see `valve_book_compare.py`). Fills 2 to 3 inch.
- `pipe_sizes.csv`: steel outside and standard inside diameter (handbook printed p.134, fig. 7.20); ductile iron
  outside diameter (AWWA C151 as tabulated on the web; the standard itself not read).
- Notes: `research/ags/extract_pipes_valves_v001.md`.
