# Dimension validation report

Source: DENAH_PKS_2.pdf (3 pages). Scale 1:150 (per title block).

| Check | Parts | Sum | Stated | Parts in PDF | Result |
|---|---|---|---|---|---|
| Hall width (L1) | 5800+5700+5700 | 17200 | 17200 | yes | PASS |
| Hall depth (L1) | 5000+5000+5000 | 15000 | 15000 | yes | PASS |
| Roof width | 10600+7800 | 18400 | 18400 | yes | PASS |
| West stair strip | 5280+3300+1000+3300 | 12880 | 12880 | yes | PASS |
| Ruang row (L2), total derived | 4500+1300+1400 | 7200 | 7200 | yes | PASS |
| Roof L slope length 10600/cos15 | calc 10974 | | stated/other 10970 | yes | PASS |
| Roof R slope length 7800/cos20 | calc 8301 | | stated/other 8295 | yes | PASS |
| Roof rise L 10600*tan15 vs R 7800*tan20 | calc 2840 | | stated/other 2839 | yes | PASS |

## Open items (need your confirmation)

- No sections/elevations: eave height, hall clear height, roof ridge height unknown (+9.00 assumed; ridge follows from 15/20 deg).
- L1 outline (ext. to x=8.925) does not align with L2 Ruang 2 (x 7.2..10.0): confirm.
- Doors to Ruang 1/2 and stair doors not dimensioned.
- Column/wall/slab sizes absent.
- Hatched void box (1400) function/depth unknown.
- Right stair dims 1500/3300/1000/3300 read from sheet 2; confirm landing direction.
- PDF is a warehouse: no kitchen/bedroom/bath; walkthrough shots mapped to existing spaces.

## ASUMSI used in model (not in PDF)

- eave_z: +9.00 m (no section/elevation in PDF)
- column: 0.30 x 0.30 m at all 16 grid points, ground to eave
- wall: 0.15 m cladding around hall, centred on grid; no windows (none drawn)
- slab: 0.20 m at +4.00
- room_height: 2.8 m clear
- doors: 0.9 x 2.1 m: hall<->stair walkways (positions approx.), hall->Ruang1/Ruang2 (not drawn in PDF)
- stairs: 2 flights x 3.3 m run, 1.0 m landing, 2.0 m rise per flight; walkway at +4.00 on 1.0 m strip
- void_box: hatched box 1400 wide, depth assumed 3000, modelled as open floor void
- cars: positions read off plan symbols, approximate; simple blocks
- materials: generic colours, no real material schedule
- ground_ext: function not stated; modelled as slab-on-grade
