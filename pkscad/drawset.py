"""Build the complete drawing set for Gudang 2 PKS (ICS-ENG-CAD-STD-001 + A1).

Model space holds every view at 1:1; each sheet is an A3 paper-space layout with scaled viewports.
Usage: python -m pkscad.drawset specs/gudang2_pks.yaml output/ [SHEET,SHEET...]
Writes <out>/PKS2-SET-REV00.dxf / .pdf (+ .dwg when cadcraft-cli is on PATH).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import ezdxf
import yaml

from pkscad import paper
from pkscad import sheets_arch as SA
from pkscad.paper import Sheet, draw_frame

PLAN_FRAME = (-7900, -8300)      # frame origin for sheets drawn in plan coordinates
DISC = {"G": "UMUM", "A": "ARSITEKTUR", "S": "STRUKTUR", "M": "MEKANIKAL", "E": "ELEKTRIKAL",
        "ME": "MEKANIKAL & ELEKTRIKAL"}


def sheet_list(spec=None, root=None):
    """(no, title, frame_origin, draw_fn, notes). draw_fn(sheet) draws in sheet units."""
    from pkscad import rework as RW
    from pkscad import sheets_detail as SD
    from pkscad import sheets_detail2 as SD2
    from pkscad import sheets_me as SM
    from pkscad import sheets_axo as AX
    from pkscad import sheets_steel as ST
    from pkscad import sheets_struct as SS
    return [
        ("G-001", "SAMPUL & DAFTAR GAMBAR", (0, 0), SD.cover, []),
        ("A-101", "DENAH LANTAI 1 - PARKIR", PLAN_FRAME, RW.owner_plan(spec, root, 0, RW.lt1_extra),
         ["7. Area luar sisi Timur = ruang lain,", "   bukan lingkup pekerjaan."] + ROAD_NOTE),
        ("A-102", "DENAH LANTAI 2", PLAN_FRAME, RW.owner_plan(spec, root, 1, RW.lt2_extra),
         ["7. Lt2 tanpa kolom tengah; kolom", "   hanya keliling (kuda-kuda 17.2 m).",
          "8. Bukaan 1300 = void, atap", "   transparan di atasnya.",
          "9. W01 9 bh (RAB E.30): 5 Utara,", "   2 Selatan, 2 Barat; posisi = ASUMSI.", "10. Jendela DWG owner & tangga Utara", "   tidak dipakai (rev 8)."]),
        ("A-103", "DENAH RENCANA ATAP", PLAN_FRAME, SA.roof_plan,
         ["7. Kemiringan Selatan 15°, Utara 20°", "   (DWG owner). Nok ±+11.19.",
          "8. Talang galvalum, RWP PVC 3\"."]),
        ("A-104", "RENCANA LANTAI LT.2", PLAN_FRAME, SM.floor_plan, ["7. Keramik 60x60 ex Platinum (E.38).",
                                                                     "8. Stop kontak lantai: lihat ME-101.",
                                                                     "9. Plint keramik h=8 cm (E.39)."]),
        ("A-105", "RENCANA PLAFON LT.2", PLAN_FRAME, SM.ceiling_plan,
         ["7. Plafon akustik 60x120 (E.37):", "   semua ruang FFL+3.00.",
          "8. Manhole 60x60 (ASUMSI) = kotak", "   bersilang (2 bh)."]),
        ("A-201", "TAMPAK BARAT", (0, 0), lambda s: SA.elev_west(s, 9000), ROAD_NOTE_VIEW),
        ("A-202", "TAMPAK TIMUR", (0, 0), lambda s: SA.elev_east(s, 9000), ROAD_NOTE_VIEW),
        ("A-203", "TAMPAK UTARA", (0, 0), lambda s: SA.elev_north(s, 9000), ROAD_NOTE_VIEW),
        ("A-204", "TAMPAK SELATAN", (0, 0), lambda s: SA.elev_south(s, 9000), ROAD_NOTE_VIEW),
        ("A-301", "POTONGAN A-A", (0, 0), SA.sec_AA, ROAD_NOTE_VIEW),
        ("A-302", "POTONGAN B-B", (0, 0), SA.sec_BB, ROAD_NOTE_VIEW),
        ("A-401", "DAFTAR PINTU & JENDELA", (0, 0), SD.door_window_schedule, []),
        ("A-501", "DETAIL TANGGA BAJA", (0, 0), SD.stair_detail, []),
        ("A-502", "DETAIL POTONGAN DINDING", (0, 0), SD.wall_detail, []),
        ("A-503", "DETAIL KUSEN & ANGKUR HEBEL", (0, 0), SD2.window_details, []),
        ("A-504", "DETAIL PLINT, LANTAI & PLAFON", (0, 0), SD2.finish_details, []),
        ("A-601", "AKSONOMETRI", (0, 0), AX.axonometric, []),
        ("S-101", "DENAH PONDASI & SLOOF", PLAN_FRAME, SS.foundation_plan,
         ["7. Denah: Lt1 = ±0.00; jalan aspal", "   eksisting 4,82 m di bawah Lt1. Urugan/galian/", "   dinding penahan antara Lt1 dan jalan:",
          "   belum ada data, tidak digambar;", "   WAJIB verifikasi ahli struktur."]),
        ("S-102", "DENAH BALOK & PLAT LT.2", PLAN_FRAME, SS.beam_plan, []),
        ("S-103", "DENAH RING & KUDA-KUDA", PLAN_FRAME, SS.ring_truss_plan, []),
        ("S-501", "DETAIL PENULANGAN", (0, 0), SS.rebar_details,
         ["7. Tulangan sesuai RAB; jarak bersih", "   < SNI 2847 di beberapa elemen:",
          "   WAJIB verifikasi ahli struktur."]),
        ("S-502", "DETAIL FOOTPLAT & PLAT", (0, 0), SS.footing_slab_details, []),
        ("S-503", "DETAIL KUDA-KUDA BAJA", (0, 0), ST.truss_details, []),
        ("S-504", "DETAIL TANGGA BAJA & ANNEX", (0, 0), ST.stair_annex_details, []),
        ("S-505", "DETAIL PRINSIP PENULANGAN", (0, 0), SD2.rebar_principles, []),
        ("ME-101", "RENCANA ME LT.2", PLAN_FRAME, SM.me_lt2, []),
        ("ME-102", "RENCANA ME LT.1", PLAN_FRAME, SM.me_lt1, []),
        ("ME-501", "DETAIL ODU & TALANG", (0, 0), ST.odu_rwp_details, []),
    ]


ROAD_NOTE = ["8. Denah: Lt1 = ±0.00; jalan aspal", "   eksisting 4,82 m di bawah Lt1.", "   Akses/lereng ke jalan: belum ada data."]
ROAD_NOTE_VIEW = ["7. Elevasi tampak/potongan: jalan aspal", "   eksisting = ±0.00, Lt1 = +4.82.", "   Lereng/dinding penahan: belum ada", "   data, tidak digambar."]

NOTES_BASE = [
    "1. Satuan mm; elevasi dalam m.",
    "2. Denah: Lt1 ±0.00, FFL Lt2 +4.90.",
    "   Tampak/potongan: jalan = ±0.00.",
    "3. Spesifikasi dari RAB Q-STK-020X26",
    "   rev 8 (kode E.xx).",
    "4. ASUMSI = usulan, perlu konfirmasi.",
    "5. Struktur wajib dihitung/diverifikasi",
    "   ahli struktur sebelum pelaksanaan.",
    "6. Arah gambar denah: kanan = Utara.",
]


def doc_no(spec, no):
    return f"{spec['project'].get('code', 'PKS2')}-{no}"


def build(spec: dict, root: Path, only=None, cleanup=True):
    paper.ensure_fonts()
    doc = ezdxf.new("R2018", setup=True)
    paper.setup(doc)
    from pkscad import sheets_me as SM
    SM.make_base_blocks(doc, spec, root)
    sheets = sheet_list(spec, root)
    total = len(sheets)
    if only and not only & {no for no, *_ in sheets}:
        raise SystemExit(f"ERROR: no sheet matches {sorted(only)}; use sheet numbers like A-503,S-505 "
                         f"(available: {', '.join(no for no, *_ in sheets)})")
    names = []
    for i, (no, title, (fx, fy), fn, notes) in enumerate(sheets):
        if only and no not in only:
            continue
        name = doc_no(spec, no)
        ps = doc.layouts.new(name)
        ps.page_setup(size=(420, 297), margins=(0, 0, 0, 0), units="mm")
        s = Sheet(doc, ps, i, fx, fy, plan=(fx, fy) == PLAN_FRAME)
        s.no, s.title = no, title
        s.sheet_rows = [(doc_no(spec, n), t) for n, t, *_ in sheets]
        fn(s)
        if (fx, fy) == PLAN_FRAME and getattr(fn, "__name__", "") != "draw":     # owner plans title themselves
            from pkscad.views import view_title
            view_title(s, 2300, PLAN_FRAME[1] + 2300, title, "1 : 100", w=8000)
        s.make_viewports()
        paper.fit_sheet(s)
        disc = DISC.get(no.split("-")[0], "")
        draw_frame(s, spec["project"], title, name, NOTES_BASE + notes, i + 1, total, disc)
        names.append(name)
    paper.finalize_layers(doc)
    paper.normalize_owner_layers(doc)
    from pkscad.declutter import declutter
    from pkscad.cleanup import dedupe_lines, verify as verify_cleanup
    doc.pkscad_cleanup = dedupe_lines(doc) if cleanup else []   # STD-001 §22: duplicates / zero-length (logged)
    bad = verify_cleanup(doc, doc.pkscad_cleanup)
    if bad:                                      # never deliver a cleanup that lost visible geometry
        raise SystemExit("ERROR: cleanup verification failed: " + "; ".join(bad[:5]))
    declutter(doc)                               # STD-001 A2: leader notes off collisions, text masks
    for n in [ly.name for ly in doc.layouts if ly.name not in names and ly.name != "Model"]:
        doc.layouts.delete(n)
    return doc, names


def main(argv):
    import time
    t0 = time.time()
    args = [a for a in argv[1:] if not a.startswith("--")]
    cleanup = "--no-cleanup" not in argv
    spec_path, out = Path(args[0]), Path(args[1])
    only = set(args[2].split(",")) if len(args) > 2 else None
    out.mkdir(parents=True, exist_ok=True)
    spec = yaml.safe_load(spec_path.read_text())
    root = spec_path.parent.parent
    spec["project"]["logo_root"] = str(root)     # logo is vectorised into the DXF; no PNG to ship
    doc, names = build(spec, root, only, cleanup)
    stem = f"{spec['project'].get('code', 'PKS2')}-SET-REV{spec['project'].get('rev', '00')}"
    if only:
        stem += "-partial"
    dxf = out / f"{stem}.dxf"
    pdf = out / f"{stem}.pdf"
    dwg = out / f"{stem}.dwg"
    for f in (dxf, pdf, dwg):                    # never leave a previous run's file beside this run's
        f.unlink(missing_ok=True)
    doc.saveas(dxf)
    from pkscad.render_layouts import render_pdf
    import ezdxf as _ez                          # plot the file as saved, so the PDF matches the delivered DXF
    render_pdf(_ez.readfile(dxf), names, pdf, out)
    print(pdf)
    dwg_note = "not requested (--no-dwg or partial build)"
    if not only and "--no-dwg" not in argv:
        if not shutil.which("cadcraft-cli"):     # no silent skip: a full build must deliver the DWG
            sys.exit("ERROR: cadcraft-cli not on PATH; DWG cannot be produced. Install it (tools/install.sh) "
                     "or pass --no-dwg explicitly (recorded in BUILD_MANIFEST.json).")
        r = subprocess.run(["cadcraft-cli", "convert", str(dxf), str(dwg)], check=False)
        if r.returncode != 0 or not dwg.is_file():
            sys.exit(f"ERROR: cadcraft-cli convert failed (exit {r.returncode}); DWG not produced")
        v = subprocess.run(["cadcraft-cli", "--version"], capture_output=True, text=True).stdout.strip()
        dwg_note = f"produced by {v} (DXF->DWG; not verified in a native CAD application)"
    outs = [dxf, pdf, dwg]
    if not only:                                 # 3D massing (A-601 source) rebuilt in the same run
        from pkscad import model3d as D
        code, rev = spec["project"].get("code", "PKS2"), spec["project"].get("rev", "00")
        m3 = [out / f"{code}-3D-REV{rev}.{e}" for e in ("obj", "dae", "dxf")]
        D.write_obj(m3[0]); D.write_dae(m3[1]); D.write_dxf3d(m3[2])  # noqa: E702
        outs += m3
    from pkscad.manifest import write_build_manifest
    write_build_manifest(out / "BUILD_MANIFEST.json", spec_path, outs, names, doc.pkscad_cleanup,
                         dict(revision=str(spec['project'].get('rev', '00')), cleanup=cleanup, only=sorted(only) if only else None, dwg=dwg_note,
                              seconds=round(time.time() - t0, 1)))


if __name__ == "__main__":
    main(sys.argv)
