"""Build the full drawing set (tampak, potongan, atap, struktur, detail, ME) for Gudang 2 PKS.

Usage: python -m pkscad.drawset specs/gudang2_pks.yaml output/
Writes <out>/set_gudang2.dxf and set_gudang2.pdf; merges with denah_gudang2.pdf (A-101/A-102)
into <out>/SET_GAMBAR_GUDANG2.pdf when present.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import ezdxf
import yaml

from pkscad import sheets_arch as SA
from pkscad.plans import A3, Sheet, draw_frame, setup
from pkscad.views import add_layers

SHEET_DX = 50000
PLAN_FRAME = (-7900, -8300)      # frame origin for sheets drawn in plan coordinates (as A-101)


def sheet_list():
    """(no, title, frame_origin, draw_fn, notes). draw_fn(sheet) draws in sheet-local units."""
    from pkscad import sheets_detail as SD
    from pkscad import sheets_me as SM
    from pkscad import sheets_struct as SS
    return [
        ("G-001", "SAMPUL & DAFTAR GAMBAR", (0, 0), SD.cover, []),
        ("A-103", "DENAH RENCANA ATAP", PLAN_FRAME, SA.roof_plan,
         ["7. Kemiringan Selatan 15°, Utara 20°", "   (DWG owner). Nok ±+11.14.",
          "8. Tata letak KK & RWP = ASUMSI."]),
        ("A-104", "RENCANA LANTAI LT.2", PLAN_FRAME, SM.floor_plan, ["7. Keramik 60x60 ex Platinum (E.38)."]),
        ("A-105", "RENCANA PLAFON LT.2", PLAN_FRAME, SM.ceiling_plan,
         ["7. Plafon akustik 60x120 (E.37)", "   +8.00 hall & ruang."]),
        ("A-201", "TAMPAK BARAT & TIMUR", (0, 0), lambda s: (SA.elev_west(s, 17700), SA.elev_east(s, 3200)), []),
        ("A-202", "TAMPAK UTARA & SELATAN", (0, 0), lambda s: (SA.elev_north(s, 17700), SA.elev_south(s, 3200)),
         []),
        ("A-301", "POTONGAN A-A", (0, 0), SA.sec_AA, []),
        ("A-302", "POTONGAN B-B", (0, 0), SA.sec_BB, []),
        ("A-501", "DETAIL TANGGA DARURAT", (0, 0), SD.stair_detail, []),
        ("A-502", "DAFTAR PINTU & JENDELA", (0, 0), SD.door_window_schedule, []),
        ("A-503", "DETAIL POTONGAN DINDING", (0, 0), SD.wall_detail, []),
        ("S-101", "DENAH PONDASI & SLOOF", PLAN_FRAME, SS.foundation_plan, []),
        ("S-102", "DENAH BALOK & PLAT", PLAN_FRAME, SS.beam_plan, []),
        ("S-103", "DENAH RING & KUDA-KUDA", PLAN_FRAME, SS.ring_truss_plan, []),
        ("S-501", "DETAIL PENULANGAN", (0, 0), SS.rebar_details, []),
        ("S-502", "DETAIL FOOTPLAT & PLAT", (0, 0), SS.footing_slab_details, []),
        ("ME-101", "RENCANA ME LT.2", PLAN_FRAME, SM.me_lt2, []),
        ("ME-102", "RENCANA ME LT.1", PLAN_FRAME, SM.me_lt1, []),
    ]


NOTES_BASE = [
    "1. Satuan mm; elevasi dalam m.",
    "2. Lt1 ±0.00, Lt2 +4.20, plafon +8.00,",
    "   ring balok +8.20 (sesuai chat).",
    "3. Spesifikasi dari RAB Q-STK-020X26",
    "   rev 6 (kode E.xx).",
    "4. ASUMSI = usulan, perlu konfirmasi.",
    "5. Struktur wajib dihitung/diverifikasi",
    "   ahli struktur sebelum pelaksanaan.",
    "6. Arah gambar denah: kanan = Utara.",
]


def build(spec: dict, root: Path, only=None):
    doc = ezdxf.new("R2018", setup=True)
    setup(doc)
    add_layers(doc)
    from pkscad import sheets_me as SM
    SM.make_base_blocks(doc, spec, root)
    msp = doc.modelspace()
    frames, titles = [], []
    for i, (no, title, (fx, fy), fn, notes) in enumerate(sheet_list()):
        if only and no not in only:
            continue
        s = Sheet(msp, i * SHEET_DX)
        fn(s)
        draw_frame(s, spec["project"], title, no, NOTES_BASE + notes, fx, fy)
        frames.append((fx + i * SHEET_DX, fy, fx + i * SHEET_DX + A3[0], fy + A3[1]))
        titles.append((no, title))
    return doc, frames


def main(argv):
    spec_path, out = Path(argv[1]), Path(argv[2])
    only = set(argv[3].split(",")) if len(argv) > 3 else None
    out.mkdir(parents=True, exist_ok=True)
    spec = yaml.safe_load(spec_path.read_text())
    root = spec_path.parent.parent
    logo = spec["project"].get("logo")
    if logo:
        shutil.copy(root / logo, out / Path(logo).name)
    doc, frames = build(spec, root, only)
    dxf = out / "set_gudang2.dxf"
    doc.saveas(dxf)
    from pkscad.render_pdf import render
    pdf = out / "set_gudang2.pdf"
    render(str(dxf), str(pdf), frames)
    denah = out / "denah_gudang2.pdf"
    if denah.exists() and not only:
        from pypdf import PdfReader, PdfWriter
        w = PdfWriter()
        rs, rd = PdfReader(str(pdf)), PdfReader(str(denah))
        w.add_page(rs.pages[0])                       # G-001
        for p in rd.pages:                            # A-101, A-102
            w.add_page(p)
        for p in rs.pages[1:]:
            w.add_page(p)
        with open(out / "SET_GAMBAR_GUDANG2.pdf", "wb") as f:
            w.write(f)
        print(out / "SET_GAMBAR_GUDANG2.pdf")


if __name__ == "__main__":
    main(sys.argv)
