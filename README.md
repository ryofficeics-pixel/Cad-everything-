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
