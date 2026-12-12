# Kos 3 lantai Semarang — desain konsep (PDF)

## Intent
Layout konsep kos 3 lantai, kamar sebanyak mungkin dengan ukuran nyaman. Output: 1 PDF A3 (5 hal). Tanpa DXF/DWG, tanpa gate ICS (dibebaskan user 2026-12-12).

## Data (user)
- Lahan 13,2 x 30 m, hadap utara. Jarak bersih 0,6 m barat/timur/selatan. GSB utara 4,5 m.
- L1: parkir mobil+motor, lobby/resepsionis, kamar jaga+KM (paling belakang). Bentang bersih 10 m, kolom depan sampai garis GSB.
- L2 mundur 4 m dari batas utara (overhang 0,5 m), cantilever kiri-kanan ~1 m. Koridor tengah 1,2 m bersih. Dapur bersama di L2. 2 tangga, tanpa lift.
- L3: kamar ~65%, rooftop 35% (laundry, jemuran, nongkrong, tower air) di selatan.
- Kamar seragam L2/L3: kasur 160x200 (1 orang), lemari, meja belajar, KM dalam di sisi luar. Tanpa airwell. f-t-f 3,6 m.

## Asumsi (ditandai "ASUMSI" di gambar)
- Modul kamar 3,0 x 5,2 m; parkir ~4 mobil + ~28 motor; struktur tower air diperbesar; dimensi struktur tidak dihitung.

## Pendekatan
Modul baru `kos/` (Python+matplotlib), terpisah dari pkscad. A3, Liberation Sans, teks >= 1,8 mm. Hal: denah L1, L2, L3, rooftop, 3D isometrik massa. Verifikasi visual PNG sebelum kirim.

## Non-goals
Gambar kerja, struktur, MEP, DXF/DWG, persetujuan apa pun.
