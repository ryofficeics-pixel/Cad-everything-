# Cad-everything

Generator gambar CAD konstruksi dari spesifikasi YAML → DXF → PDF (A3, 1:100).

- `specs/*.yaml` — data proyek (grid, kolom, parkir, dinding, tangga, atap)
- `pkscad/plans.py` — generator DXF (ezdxf), layer standar `A-*`/`S-*`
- `pkscad/render_pdf.py` — DXF → PDF per lembar A3, skala sebenarnya
- `tools/install.sh` — install ezdxf/matplotlib/pyyaml + CADCraft CLI (github.com/storytold/cadcraft)
- `tools/build_plans.sh` — jalankan seluruh pipeline; jika `cadcraft-cli` ada: validasi + DWG

```sh
./tools/install.sh
./tools/build_plans.sh specs/pks_semarang_add1.yaml output
```

Output: `output/denah.dxf`, `output/denah.pdf` (A-101 Denah Lt1, A-102 Denah Lt2), `output/denah.dwg`.

## Re-sheet DWG owner → A3 1:100 (kop PT. Solusi Teknologi Konstruksi)

```sh
python -m pkscad.rework specs/gudang2_pks.yaml output
cadcraft-cli convert output/denah_gudang2.dxf output/denah_gudang2.dwg
```

- Sumber: `source/DENAH PKS GUDANG 2.dwg` (dikonversi via `cadcraft-cli`)
- Geometri owner disalin apa adanya; label ruang/elevasi, grid as, catatan, kop & logo (`assets/logo/stk.png`) dari spec.
- Dimensi yang hilang geometrinya setelah konversi DWG→DXF di-render ulang (dimscale 25 untuk 1:100).
- Output: `output/denah_gudang2.{dxf,dwg,pdf}` (A-101 Lt1, A-102 Lt2). `output/denah.*` = konsep awal (superseded).

## Set gambar lengkap Gudang 2 PKS (standar ICS-ENG-CAD-STD-001 Rev00 + A1)

```sh
pip install ezdxf pymupdf pypdf shapely pyyaml
python -m pkscad.drawset specs/gudang2_pks.yaml output        # DXF + PDF (+ DWG via cadcraft-cli)
python -m pkscad.qc output/PKS2-SET-REV00.dxf                 # output/QC_REPORT.md
python -c "from pathlib import Path; from pkscad import model3d as D; o=Path('output'); D.write_obj(o/'PKS2-3D-REV00.obj'); D.write_dae(o/'PKS2-3D-REV00.dae'); D.write_dxf3d(o/'PKS2-3D-REV00.dxf')"
```

- Model space 1:1 (semua view ukuran nyata); tiap lembar = layout A3 di paper space dengan viewport berskala
  (`pkscad/paper.py`), kop sesuai §3.4 (logo, proyek, lokasi, klien, disiplin, skala/"AS SHOWN", tanggal, revisi,
  digambar/diperiksa/disetujui, status, no. lembar / total).
- Layer ISO 13567 (`A-WALL-CUT`, `S-COL`, `E-POWER`, `G-TITLE`, …), warna → lineweight sesuai CTB kantor (§5.4),
  font Arial (Liberation Sans di Linux), teks cetak ≥ 1.8 mm, dimstyle tunggal `ICS` (§8.2).
- PDF dirender per layout dengan backend PyMuPDF (`pkscad/render_layouts.py`), monokrom.
- 3D: `PKS2-3D-REV00.dae` (Collada, import langsung ke SketchUp → Save As .skp), `.obj`, `.dxf` (3DFACE).
- Isi: G-001, A-101…A-105, A-201…A-204, A-301/302, A-401, A-501/502, A-601, S-101…103, S-501…504,
  ME-101/102, ME-501.

## ICS CAD anti-slop QA engine (`icsqa/`)

Deterministic QA + delivery gate for DXF drawing sets against ICS-ENG-CAD-STD-001 Rev00 + A1.
Reference-repo audit and reuse/build decision: `docs/anti-slop/REPO_AUDIT.md`. Design: `icsqa/ARCHITECTURE.md`.

```bash
python -m icsqa.CAD_DELIVERY_GATE output/PKS2-SET-REV00.dxf --pdf output/PKS2-SET-REV00.pdf --out output/qa
python -m pytest icsqa/tests -q        # seeded defect fixtures, false-positive guards, contract tests
```

- Verdict: CRITICAL/HIGH → FAIL; MEDIUM or unexecuted automated check → CONDITIONAL PASS; else PASS.
- Release (IFR/IFA/IFC/ASB) stays BLOCKED until authorised people sign the HUM/CRD approvals (see Signing).
- Checks that cannot run are reported NOT_CHECKED, never PASS. Source files are hashed and never modified.
- **PASS does not equal engineering approval.**

## Audit & QA (2026-12-05)

- `AUDIT_FULL.md`, `VISUAL_QA_AUDIT.md` — audit results, residual findings, limitations.
- `tools/build_all.sh` — reproducible build + QA + tests; `output/BUILD_MANIFEST.json`, `output/qa/` (report, JSON, evidence manifest, previews, tiles).
- Superseded outputs: `output/archive/`.

## Signing (human approvals)

1. QA lead adds each real signer (name, roles, allowed rules, OpenSSH public key, valid_until) to
   `icsqa/AUTHORIZED_SIGNERS.yaml` via a reviewed commit. Never add a signer on someone's behalf.
2. Signer writes a record for the build under test (`revision`, `build_id`, `dxf_sha256` from `output/qa/CAD_QA_RESULT.json`),
   e.g. `rule: HUM-002, signer: S01, name: ..., role: Checker, decision: APPROVED, date: 2026-12-06T09:00:00Z, scope: ALL`.
3. `python -m icsqa.approvals sign rec.yaml ~/.ssh/id_ed25519` (signer's own key), collect records in `approvals.yaml`.
4. `python -m icsqa.CAD_DELIVERY_GATE output/PKS2-SET-REV00.dxf --pdf output/PKS2-SET-REV00.pdf --out output/qa
   --approvals approvals.yaml --target IFC`. Rejected records are listed with the reason.
