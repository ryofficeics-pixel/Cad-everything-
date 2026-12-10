"""Bangun Excel RAB gudang 30x60 (IWF, pelana). Semua volume = rumus hidup yang merujuk PARAM / sheet analisis."""
import math, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import design as D

OUT = sys.argv[1] if len(sys.argv) > 1 else "RAB_Gudang_30x60.xlsx"
wb = Workbook()
HDR = PatternFill("solid", fgColor="1F3864"); SEC = PatternFill("solid", fgColor="D9E2F3"); SUB = PatternFill("solid", fgColor="F2F2F2")
WH = Font(bold=True, color="FFFFFF", name="Arial", size=10); B = Font(bold=True, name="Arial", size=10)
N = Font(name="Arial", size=10); INP = Font(name="Arial", size=10, color="0000FF"); NOTE = Font(name="Arial", size=9, italic=True, color="595959")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
RP = '#,##0;[Red]-#,##0'; NUM = '#,##0.00'; NUM1 = '#,##0.0'
REF = {}                      # nama -> alamat absolut
def R(k): return REF[k]
SPECIAL = {"prev", "b1", "b2", "c2", "c3", "c4", "g10"}
def fm(s): return s.format_map(type("M", (dict,), {"__missing__": lambda self, k: ("{" + k + "}") if k in SPECIAL else R(k)})())
def hdr(ws, row, vals, widths=None):
    for i, v in enumerate(vals, 1):
        c = ws.cell(row, i, v); c.font = WH; c.fill = HDR; c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = BOX
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
def title(ws, t, sub=None):
    ws["A1"] = t; ws["A1"].font = Font(bold=True, size=14, name="Arial")
    if sub: ws["A2"] = sub; ws["A2"].font = NOTE
def setup(ws):
    ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.sheet_view.showGridLines = False

# =============== PARAM ===============
wsP = wb.active; wsP.title = "PARAM"; setup(wsP)
title(wsP, "PARAMETER & ASUMSI DESAIN", "Sel biru = input (ubah di sini, seluruh RAB ikut). Sel hitam = rumus. ASUMSI = belum ada data/konfirmasi owner.")
hdr(wsP, 4, ["Kode", "Parameter", "Nilai", "Satuan", "Sumber / keterangan"], [14, 52, 14, 10, 78])
prow = [5]
def par(key, label, val, unit, note, inp=True):
    r = prow[0]; wsP.cell(r, 1, key).font = N; wsP.cell(r, 2, label).font = N
    c = wsP.cell(r, 3, val if not isinstance(val, str) else fm(val)); c.font = INP if inp else N; c.border = BOX
    c.number_format = NUM if isinstance(val, float) or (isinstance(val, str) and not inp) else 'General'
    wsP.cell(r, 4, unit).font = N; wsP.cell(r, 5, note).font = NOTE
    REF[key] = f"PARAM!$C${r}"; prow[0] += 1
def psec(t):
    r = prow[0]; wsP.cell(r, 1, t).font = B
    for i in range(1, 6): wsP.cell(r, i).fill = SEC
    prow[0] += 1
psec("GEOMETRI (dari DWG owner 'PKS Semarang' & permintaan)")
par("L", "Lebar bentang gudang (arah portal)", 30.0, "m", "DWG: gudang 30x60 m")
par("LEN", "Panjang gudang", 60.0, "m", "DWG")
par("H", "Tinggi sisi (FFL -> bawah rafter di kolom)", 6.0, "m", "Permintaan owner: tinggi samping 6 m")
par("slope", "Kemiringan atap pelana", 10.0, "derajat", "ASUMSI (lazim galvalum spandek 8-15 deg)")
par("bay", "Jarak portal (as ke as)", 6.0, "m", "ASUMSI; 10 bentang x 6 m = 60 m")
par("ovh", "Overstek atap (proyeksi horizontal)", 0.5, "m", "ASUMSI; sisa lahan >=1.5 m dari dinding ke batas lahan (DWG)")
par("nframes", "Jumlah portal", "={LEN}/{bay}+1", "bh", "rumus", False)
par("rise", "Tinggi puncak di atas sisi", "={L}/2*TAN(RADIANS({slope}))", "m", "rumus", False)
par("rl", "Panjang miring rafter (1 sisi, as ke as)", "=({L}/2)/COS(RADIANS({slope}))", "m", "rumus", False)
par("ffl", "Elevasi lantai gudang (FFL) dari jalan = 0.00", 0.70, "m", "Owner: lantai gudang & loading dock +0.70 (halaman landai 0 -> +0.60)")
par("ridge", "Elevasi puncak atap", "={ffl}+{H}+{rise}", "m", "rumus", False)
par("eave", "Elevasi sisi atap", "={ffl}+{H}", "m", "rumus", False)
par("dock_len", "Panjang loading dock", 27.0, "m", "DWG (strip 27.0 x 2.4)")
par("dock_w", "Lebar loading dock", 2.4, "m", "DWG")
par("ramp_a", "Luas ramp/tangga dock (segitiga di DWG)", 7.2, "m2", "DWG 3.0 x 2.4 (dibulatkan)")
par("A_floor", "Luas lantai gudang", "={L}*{LEN}", "m2", "rumus", False)
par("A_dock", "Luas dock + ramp", "={dock_len}*{dock_w}+{ramp_a}", "m2", "rumus", False)
par("A_pad", "Luas pad urugan (gudang+1 m tiap sisi + dock)", "=({L}+2)*({LEN}+2)+{A_dock}", "m2", "rumus", False)
par("A_yard", "Luas halaman cor beton (jalan cor, bay truk, akses)", 647.0, "m2", "DWG: lahan dalam 2,640 m2 - gudang - dock - gudang botol - blok toilet; verifikasi ukur ulang")
par("A_botol", "Gudang botol 6 x 12 m, T=4 m", 72.0, "m2", "DWG: dinding hebel+spandek, rangka baja ringan, pintu double swing 3x3")
par("A_blok", "Blok musholla + toilet + pos jaga (footprint)", 55.9, "m2", "DWG 11.76 x 4.75 m")
psec("SELUBUNG & LANTAI")
par("hh", "Tinggi dinding hebel bawah gudang", 2.0, "m", "ASUMSI (di atasnya spandek galvalum 0.30 biru)")
par("t_floor", "Tebal lantai beton gudang (K-300)", 0.15, "m", "ASUMSI: lantai kerja forklift ringan/rak; perlu data beban rak")
par("t_sirtu", "Tebal sirtu/agregat di bawah lantai", 0.10, "m", "ASUMSI")
par("t_yard", "Tebal jalan cor halaman (K-300)", 0.20, "m", "ASUMSI untuk truk")
par("sky", "Porsi atap transparan fiberglass", 0.03, "", "ASUMSI 3% area atap (pencahayaan alami)")
par("hebel_k", "Tulangan lantai: wiremesh M8-150 (kg/m2)", 5.27, "kg/m2", "2 x (1000/150) x 0.395 kg/m")
psec("PONDASI (pendahuluan - perlu sondir/boring)")
par("fB", "Telapak kolom utama (bujur sangkar)", 1.5, "m", "ASUMSI qa=100 kPa; V servis 79 kN, H servis 49 kN")
par("ft", "Tebal telapak", 0.40, "m", "ASUMSI")
par("fd", "Kedalaman dasar telapak dari muka tanah asli 0.00", 1.5, "m", "ASUMSI")
par("pd", "Dimensi pedestal kolom utama", 0.5, "m", "ASUMSI")
par("n_main", "Jumlah kolom utama", "=2*{nframes}", "bh", "rumus", False)
par("n_wind", "Jumlah kolom angin dinding ujung (depan+belakang)", 8, "bh", "4 per sisi, jarak 6 m")
par("sl_len", "Panjang sloof pengikat 25/40 (melintang tiap portal + 2 memanjang)", "={nframes}*{L}+2*{LEN}", "m", "rumus; menahan thrust portal", False)
psec("PINTU (ASUMSI posisi/ukuran; owner: 3 rolling door + 1 pintu besi)")
par("n_rd", "Rolling door", 3, "bh", "DWG: 3 rolling door")
par("w_rd", "Lebar rolling door", 3.0, "m", "ASUMSI")
par("h_rd", "Tinggi rolling door", 3.5, "m", "ASUMSI")
par("n_pb", "Pintu besi 1.0 x 2.1", 1, "bh", "DWG: 1 pintu besi")
par("n_pd", "Pintu darurat 1.1 x 2.1 (belakang)", 2, "bh", "ASUMSI rekomendasi jalur evakuasi (jarak tempuh 60 m)")
psec("HITUNGAN TURUNAN")
par("perim", "Keliling dinding gudang", "=2*({L}+{LEN})", "m", "rumus", False)
par("roof_a", "Luas atap (termasuk overstek)", "=2*({rl}+{ovh}/COS(RADIANS({slope})))*({LEN}+2*{ovh})", "m2", "rumus", False)
par("gable_a", "Luas segitiga dinding gable (2 sisi)", "=2*0.5*{L}*{rise}", "m2", "rumus", False)
par("op_lo", "Bukaan di zona hebel", "={n_rd}*{w_rd}*MIN({h_rd},{hh})+{n_pb}*1*MIN(2.1,{hh})+{n_pd}*1.1*MIN(2.1,{hh})", "m2", "rumus", False)
par("op_hi", "Bukaan di zona spandek", "={n_rd}*{w_rd}*MAX({h_rd}-{hh},0)+{n_pb}*1*MAX(2.1-{hh},0)+{n_pd}*1.1*MAX(2.1-{hh},0)", "m2", "rumus", False)

# =============== STRUKTUR ===============
wsS = wb.create_sheet("STRUKTUR"); setup(wsS)
title(wsS, "ANALISA STRUKTUR PENDAHULUAN & KUANTITAS BAJA", "Analisis 2D portal sendi-sendi (kekakuan matriks, 8 elemen/batang). PENDAHULUAN - wajib ditinjau ahli struktur berlisensi; bukan persetujuan struktur.")
hdr(wsS, 4, ["Item", "Uraian", "Nilai", "Satuan", "Keterangan"], [14, 58, 16, 10, 80])
srow = [5]
def srow_(key, label, val, unit, note="", inp=False, fmt=None):
    r = srow[0]; wsS.cell(r, 1, key).font = N; wsS.cell(r, 2, label).font = N
    c = wsS.cell(r, 3, val if not isinstance(val, str) else fm(val)); c.font = INP if inp else N; c.border = BOX
    if fmt: c.number_format = fmt
    wsS.cell(r, 4, unit).font = N; wsS.cell(r, 5, note).font = NOTE
    if key: REF[key] = f"STRUKTUR!$C${r}"
    srow[0] += 1
def ssec(t):
    r = srow[0]; wsS.cell(r, 1, t).font = B
    for i in range(1, 6): wsS.cell(r, i).fill = SEC
    srow[0] += 1

best = D.design(); wt, sc, sr, res, env, reac, gov, uy, ux, rc, rr, cc, cr = best
P = D.P; q = P["q_wind"]
ssec("BEBAN (SNI 1727 - acuan; nilai ASUMSI)")
srow_("", "Beban mati atap (rangka+penutup+gording+MEP)", P["DL_roof"], "kN/m2", "ASUMSI", True)
srow_("", "Beban hidup atap tereduksi", P["LL_roof"], "kN/m2", "SNI 1727: 0.96 x R1 (A_trib>56 m2) ~ 0.58", True)
srow_("", "Tekanan angin dasar q", q, "kN/m2", "ASUMSI V~30-32 m/s Semarang, Kz,Kd; verifikasi", True)
srow_("", "Faktor G ; GCpi", f"{P['G']} ; +/-{P['GCpi']}", "", "Cp: dinding datang +0.8, pergi -0.5; atap datang -0.9, pergi -0.5")
srow_("", "Mutu baja IWF", "BJ37 (fy 240 MPa, E 200 GPa)", "", "ASUMSI; IWF lokal SNI 07-2054 / JIS G3101 SS400")
srow_("", "Kombinasi", "1.4D; 1.2D+1.6L; 1.2D+W+0.5L; 0.9D+W (W: GCpi +/-)", "", "SNI 1727:2020 / 1729:2020 (LRFD)")
ssec("PROFIL TERPILIH (profil terringan yang lolos kekuatan + lendutan)")
srow_("sec_col", "Kolom utama", sc["name"], "", f"{sc['kgm']:.1f} kg/m (hitung); cek rasio {rc:.2f}  (K=2.2 sway, Lb=1.5 m girt)")
srow_("sec_raf", "Rafter", sr["name"], "", f"{sr['kgm']:.1f} kg/m (hitung); cek rasio {rr:.2f}  (Lb=2.4 m, bracing flens tiap 2 gording)")
srow_("kg_col", "Berat kolom", round(sc["kgm"], 1), "kg/m", "dari dimensi x 7.85, faktor fillet 1.027", True)
srow_("kg_raf", "Berat rafter", round(sr["kgm"], 1), "kg/m", "idem", True)
ssec("GAYA DALAM TERFAKTOR (portal tipikal, bentang tributari 6 m)")
srow_("", "Momen maksimum (sudut/knee)", round(float(env[0][0])), "kN.m", f"kombinasi {gov.get((0,'M'))}", fmt='#,##0')
srow_("", "Gaya aksial maks kolom / rafter", f"{env[0][1]:.0f} / {env[1][1]:.0f}", "kN", "")
srow_("", "Geser maks kolom / rafter", f"{env[0][2]:.0f} / {env[1][2]:.0f}", "kN", "")
srow_("", "phi.Mn kolom ; phi.Pn kolom", f"{cc['phiMn']:.0f} kN.m ; {cc['phiPn']:.0f} kN", "", f"Mp={cc['Mp']:.0f} kN.m, kompak")
srow_("", "phi.Mn rafter ; phi.Pn rafter", f"{cr['phiMn']:.0f} kN.m ; {cr['phiPn']:.0f} kN", "", f"Mp={cr['Mp']:.0f} kN.m, kompak")
srow_("", "Lendutan puncak D+L (servis) / batas L/250", f"{uy:.0f} mm / {P['L']*1000/250:.0f} mm", "", "OK")
srow_("", "Goyang sisi 0.6W / batas H/150", f"{ux:.0f} mm / {P['H']*1000/150:.0f} mm", "", "OK")
vmax = max(abs(reac['1.2D+1.6L'][1]), abs(reac['1.2D+1.6L'][3])); hmax = max(abs(reac['1.2D+1.6L'][0]), abs(reac['1.2D+1.6L'][2]))
srow_("", "Reaksi tumpuan terfaktor: V maks ; H (thrust)", f"{vmax:.0f} kN ; {hmax:.0f} kN", "", "H ditahan sloof pengikat melintang (tulangan min 4D16) + pelat lantai")
up = min(min(reac['0.9D+1.0Wa'][1], reac['0.9D+1.0Wa'][3]), min(reac['0.9D+1.0Wb'][1], reac['0.9D+1.0Wb'][3]))
srow_("", "Gaya cabut (0.9D+W) per kolom", f"{max(0,-up):.0f} kN" if up < 0 else "tidak ada", "", "angkur M24 x4 per kolom")
srow_("", "Gording C150x50x20x3.2 (BJ34), jarak 1.2 m, bentang 6 m + 2 trekstang", "rasio ~0.95", "", "Mu~8.9 kN.m vs phi.Mn~9.7 kN.m (penampang efektif); konfirmasi tabel pabrikan")
ssec("KUANTITAS BAJA (rumus)")
srow_("kg_pur", "Gording C150x50x20x3.2", 7.29, "kg/m", "(150+2x50+2x20)x3.2x7.85e-3", True)
srow_("kg_girt", "Girt dinding C100x50x20x2.3", 4.33, "kg/m", "", True)
srow_("kg_wc", "Kolom angin IWF 300x150x6.5x9", 36.7, "kg/m", "tabel", True)
srow_("kg_rod", "Besi bulat D10 (trekstang) / D20 (bracing)", "0.617 / 2.47", "kg/m", "")
srow_("w_col", "Berat kolom utama", "={nframes}*2*{H}*{kg_col}", "kg", "rumus", fmt='#,##0')
srow_("w_raf", "Berat rafter", "={nframes}*2*{rl}*{kg_raf}", "kg", "rumus", fmt='#,##0')
srow_("w_wc", "Berat kolom angin (4 per ujung, tinggi s.d. rafter)", "=2*(2*({H}+6*TAN(RADIANS({slope})))+2*({H}+12*TAN(RADIANS({slope}))))*{kg_wc}", "kg", "x=6,12,18,24 m", fmt='#,##0')
srow_("w_conn", "Pelat sambung, base plate, stiffener, haunch (12%)", "=0.12*({w_col}+{w_raf}+{w_wc})", "kg", "ASUMSI 12% dari berat utama", fmt='#,##0')
srow_("w_iwf", "TOTAL IWF + pelat", "={w_col}+{w_raf}+{w_wc}+{w_conn}", "kg", "", fmt='#,##0')
srow_("n_pl", "Jumlah gording memanjang (2 sisi)", "=2*(ROUNDUP({rl}/1.2,0)+1)", "garis", "jarak 1.2 m", fmt='0')
srow_("w_pur", "Berat gording", "={n_pl}*({LEN}+2*{ovh})*{kg_pur}", "kg", "", fmt='#,##0')
srow_("w_girt", "Berat girt dinding (4 garis/sisi samping, 4/sisi ujung)", "=(2*4*{LEN}+2*4*{L})*{kg_girt}", "kg", "", fmt='#,##0')
srow_("w_trek", "Trekstang D10 (2 baris/bentang, 2 sisi)", "=({nframes}-1)*2*2*{rl}*0.617", "kg", "", fmt='#,##0')
srow_("w_brace", "Bracing X D20 atap (3 bentang x 2 sisi x 2) + dinding (3 x 2 x 2)", "=(3*2*2*SQRT({bay}^2+{rl}^2)+3*2*2*SQRT({bay}^2+{H}^2))*2.47", "kg", "", fmt='#,##0')
srow_("w_rod", "TOTAL besi bulat", "={w_trek}+{w_brace}", "kg", "", fmt='#,##0')
srow_("n_htb", "Baut mutu tinggi M20 (sambungan knee & puncak)", "={nframes}*28", "bh", "", fmt='#,##0')
srow_("n_ang", "Angkur M24 L600 (4/kolom utama) + M20 (4/kolom angin)", "=4*{n_main}+4*{n_wind}", "bh", "", fmt='#,##0')
srow_("a_cat", "Luas cat IWF (22 m2/ton)", "={w_iwf}/1000*22", "m2", "", fmt='#,##0')
wsS.freeze_panes = "A5"

# =============== LISTRIK ===============
wsE = wb.create_sheet("LISTRIK"); setup(wsE)
title(wsE, "PENERANGAN, LUX, SAKLAR, STOP KONTAK & BEBAN", "Lokasi titik: lihat gambar A-102. Acuan indikatif: SNI 6197 (pencahayaan), Permenaker 5/2018 - verifikasi sebelum konstruksi.")
hdr(wsE, 4, ["Item", "Uraian", "Nilai", "Satuan", "Keterangan"], [14, 58, 16, 10, 80])
erow = [5]
def e_(key, label, val, unit, note="", inp=False, fmt=None):
    r = erow[0]; wsE.cell(r, 1, key).font = N; wsE.cell(r, 2, label).font = N
    c = wsE.cell(r, 3, val if not isinstance(val, str) or not val.startswith("=") else fm(val)); c.font = INP if inp else N; c.border = BOX
    if fmt: c.number_format = fmt
    wsE.cell(r, 4, unit).font = N; wsE.cell(r, 5, note).font = NOTE
    if key: REF[key] = f"LISTRIK!$C${r}"
    erow[0] += 1
def esec(t):
    r = erow[0]; wsE.cell(r, 1, t).font = B
    for i in range(1, 6): wsE.cell(r, i).fill = SEC
    erow[0] += 1
esec("A. KEBUTUHAN LUX (metode lumen)")
e_("lux_min", "Lux minimum gudang umum (indikatif)", 100, "lux", "SNI 6197/Permenaker 5/2018 - indikatif", True)
e_("lux_tgt", "Lux target desain (area bongkar-muat/picking)", 200, "lux", "ASUMSI praktik; owner: min lux", True)
e_("lamp_w", "Daya lampu highbay LED", 100, "W", "DWG: 50 lampu highbay 100 W", True)
e_("lamp_eff", "Efikasi lampu (termasuk driver)", 150, "lm/W", "ASUMSI produk IP65 4000K", True)
e_("uf", "Faktor utilisasi (konservatif)", 0.60, "", "RCR rendah, reflektansi rendah; ASUMSI", True)
e_("mf", "Faktor pemeliharaan", 0.80, "", "ASUMSI", True)
e_("n_hb", "Jumlah lampu highbay (DWG)", 50, "bh", "5 baris x 10 kolom, jarak 6 x 6 m (selaras portal)", True)
e_("E_calc", "Lux rata-rata hasil", "={n_hb}*{lamp_w}*{lamp_eff}*{uf}*{mf}/{A_floor}", "lux", "E = N.phi.UF.MF / A", fmt='#,##0')
e_("n_req_t", "Lampu dibutuhkan utk lux target", "=ROUNDUP({lux_tgt}*{A_floor}/({lamp_w}*{lamp_eff}*{uf}*{mf}),0)", "bh", "", fmt='0')
e_("n_req_m", "Lampu dibutuhkan utk lux minimum", "=ROUNDUP({lux_min}*{A_floor}/({lamp_w}*{lamp_eff}*{uf}*{mf}),0)", "bh", "", fmt='0')
e_("", "Status lux", '=IF({E_calc}>={lux_tgt},"OK >= target","KURANG dari target")', "", "S/Hm = 6/(6.0-0.8) = 1.15 <= 1.3 (merata)")
esec("B. TITIK & PERALATAN (posisi pada gambar A-102)")
e_("n_circ", "Sirkuit lampu (1 baris = 1 sirkuit, 5 lampu = 500 W)", 10, "sirkuit", "L1..L10", True)
e_("n_sw", "Saklar tunggal IP55 (1 per sirkuit)", 10, "bh", "Bank S1 (L1-L5) dekat pintu besi depan; bank S2 (L6-L10) dekat pintu darurat belakang", True)
e_("n_em", "Lampu emergency LED 3 jam", 8, "bh", "sisi dinding samping", True)
e_("n_ex", "Lampu EXIT", 3, "bh", "pintu besi, 2 pintu darurat", True)
e_("n_sk", "Stop kontak 16 A IP55 (pada kolom, 5 per sisi)", 10, "bh", "tiap 12 m, y=6,18,30,42,54 m", True)
e_("n_3p", "Stop kontak industri 3P+N+E 32 A (dock/charger)", 2, "bh", "dekat rolling door", True)
e_("n_apar", "APAR 6 kg ABC", 10, "bh", "1 per +-180 m2 (min. 1 per 200 m2), tinggi 1.2 m", True)
e_("avg_home", "Panjang rata-rata home run panel -> baris", 35, "m", "ASUMSI", True)
e_("row_len", "Panjang kabel antar lampu satu baris", 24, "m", "x=3..27 m", True)
esec("C. BEBAN TERPASANG & DAYA PLN (ASUMSI)")
e_("p_light", "Penerangan gudang (incl. driver 5%)", "={n_hb}*{lamp_w}*1.05/1000", "kVA", "", fmt=NUM)
e_("p_sk", "Stop kontak 10 x 0.5 kVA, DF 0.5", "=10*0.5*0.5", "kVA", "", fmt=NUM)
e_("p_3p", "Stop kontak industri 2 x 5 kVA, DF 0.5", "=2*5*0.5", "kVA", "", fmt=NUM)
e_("p_pump", "Pompa transfer 0.75 kW + pompa sumur 0.75 kW", 1.9, "kVA", "", True, NUM)
e_("p_ann", "Blok musholla/toilet/pos (+1 AC 1 PK) + gudang botol", 3.5, "kVA", "ASUMSI", True, NUM)
e_("p_tot", "Beban kebutuhan total", "={p_light}+{p_sk}+{p_3p}+{p_pump}+{p_ann}", "kVA", "", fmt=NUM)
e_("p_pln", "Daya PLN disarankan (x1.25)", '=IF({p_tot}*1.25<=16.5,"3x25A = 16.5 kVA",IF({p_tot}*1.25<=23,"3x35A = 23 kVA",IF({p_tot}*1.25<=33,"3x50A = 33 kVA","3x63A = 41.5 kVA")))', "", "biaya penyambungan PLN & kWh meter DI LUAR RAB")

# =============== AIR ===============
wsA = wb.create_sheet("AIR"); setup(wsA)
title(wsA, "AIR BERSIH, AIR KOTOR, TANDON & DRAINASE", "Hitungan pendahuluan; jumlah pengguna ASUMSI. Konsumsi acuan SNI 03-7065 (pabrik/gudang 40-60 L/org/hari).")
hdr(wsA, 4, ["Item", "Uraian", "Nilai", "Satuan", "Keterangan"], [14, 58, 16, 10, 80])
arow = [5]
def a_(key, label, val, unit, note="", inp=False, fmt=None):
    r = arow[0]; wsA.cell(r, 1, key).font = N; wsA.cell(r, 2, label).font = N
    c = wsA.cell(r, 3, val if not isinstance(val, str) or not val.startswith("=") else fm(val)); c.font = INP if inp else N; c.border = BOX
    if fmt: c.number_format = fmt
    wsA.cell(r, 4, unit).font = N; wsA.cell(r, 5, note).font = NOTE
    if key: REF[key] = f"AIR!$C${r}"
    arow[0] += 1
a_("w_org", "Jumlah pengguna harian (karyawan+sopir+tamu)", 30, "orang", "ASUMSI", True)
a_("w_lpd", "Kebutuhan per orang", 50, "L/org/hari", "SNI 03-7065 (40-60)", True)
a_("w_wudhu", "Wudhu musholla (20 jamaah x 20 L)", 400, "L/hari", "ASUMSI", True)
a_("w_clean", "Pembersihan/penyiraman", 300, "L/hari", "ASUMSI", True)
a_("w_tot", "Kebutuhan air bersih total", "={w_org}*{w_lpd}+{w_wudhu}+{w_clean}", "L/hari", "", fmt='#,##0')
a_("tank_up", "Tandon atas (di atas dak blok toilet) 2 x 1,100 L", 2200, "L", "cadangan 1 hari; head +-4.5 m dari dak +3.0", True, '#,##0')
a_("tank_dn", "Tandon bawah (ground tank)", 3100, "L", "cadangan >1.4 hari + buffer pompa", True, '#,##0')
a_("w_ok", "Cek cadangan tandon atas >= 1 hari", '=IF({tank_up}>={w_tot},"OK","KURANG")', "", "")
a_("wv_waste", "Air limbah (80% dari domestik+wudhu)", "=0.8*({w_org}*{w_lpd}+{w_wudhu})", "L/hari", "", fmt='#,##0')
a_("st_vol", "Volume septic tank min. (2 hari + lumpur)", "=2*{wv_waste}/1000+{w_org}*0.03*3", "m3", "lumpur 30 L/org/thn x 3 thn; disediakan 4.5 m3", fmt=NUM)
a_("rain_q", "Debit hujan atap (i=150 mm/jam, C=0.9)", "=0.9*150*{roof_a}/3600", "L/s", "talang & downpipe, ditampung U-ditch keliling", fmt=NUM1)
a_("n_dp", "Jumlah downpipe 4 inci (tiap 12 m, 2 sisi)", "=2*({LEN}/12+1)", "bh", "kapasitas +-9 L/s/ pipa 4\" -> cek", fmt='0')
a_("src", "Sumber air", "Sumur bor (opsional) / PDAM", "", "ASUMSI; hapus item sumur bor jika PDAM tersedia")

# =============== RAB ===============
wsR = wb.create_sheet("RAB"); setup(wsR)
title(wsR, "RENCANA ANGGARAN BIAYA - GUDANG 30 x 60 m (STRUKTUR BAJA IWF, ATAP PELANA GALVALUM 0.30 BIRU)", "ESTIMASI KELAS 4/5 (ASUMSI harga pasar Semarang 2026, belum survei vendor). Sel biru = harga satuan input. Bukan penawaran.")
hdr(wsR, 4, ["No", "Uraian pekerjaan", "Sat", "Volume", "Harga satuan (Rp)", "Jumlah (Rp)", "Dasar volume / asumsi"], [6, 62, 8, 14, 18, 20, 70])
r = [5]; SUBT = {}; secs = []
def sec(code, name):
    wsR.cell(r[0], 1, code).font = B; wsR.cell(r[0], 2, name).font = B
    for i in range(1, 8): wsR.cell(r[0], i).fill = SEC
    secs.append((code, name, r[0])); r[0] += 1; return r[0]
def item(no, desc, unit, vol, price, note=""):
    rr = r[0]
    wsR.cell(rr, 1, no).font = N; wsR.cell(rr, 2, desc).font = N; wsR.cell(rr, 3, unit).font = N
    c = wsR.cell(rr, 4, fm(vol) if isinstance(vol, str) else vol); c.font = N if isinstance(vol, str) else INP; c.number_format = NUM
    c = wsR.cell(rr, 5, price); c.font = INP; c.number_format = RP
    c = wsR.cell(rr, 6, f"=D{rr}*E{rr}"); c.font = N; c.number_format = RP
    wsR.cell(rr, 7, note).font = NOTE
    for i in range(1, 8): wsR.cell(rr, i).border = BOX
    r[0] += 1
def endsec(code, first):
    rr = r[0]; wsR.cell(rr, 2, f"JUMLAH {code}").font = B
    c = wsR.cell(rr, 6, f"=SUM(F{first}:F{rr-1})"); c.font = B; c.number_format = RP
    for i in range(1, 8): wsR.cell(rr, i).fill = SUB
    SUBT[code] = f"RAB!$F${rr}"; r[0] += 2

f = sec("A", "PEKERJAAN PERSIAPAN")
item("A.1", "Mobilisasi & demobilisasi alat/tenaga", "ls", 1, 25_000_000)
item("A.2", "Direksi keet, gudang material, air & listrik kerja", "ls", 1, 30_000_000)
item("A.3", "Pengukuran, bouwplank & titik as portal", "ls", 1, 12_000_000)
item("A.4", "Pembersihan & perataan lahan (dalam batas lahan)", "m2", 2640, 12_000, "DWG: lahan dalam 2,640 m2")
item("A.5", "Penyelidikan tanah: sondir 3 titik (kedalaman s.d. 12 m)", "titik", 3, 3_500_000, "wajib sebelum finalisasi pondasi")
item("A.6", "K3 konstruksi (APD, rambu, P3K, pagar proyek)", "ls", 1, 18_000_000)
item("A.7", "Shop drawing, as-built & dokumentasi", "ls", 1, 15_000_000)
endsec("A", f)

f = sec("B", "PEKERJAAN TANAH & URUGAN (halaman landai 0.00 -> +0.60; lantai gudang/dock +0.70)")
item("B.1", "Galian tanah pondasi telapak + sloof", "m3", "={n_main}*({fB}+0.4)^2*{fd}+{n_wind}*1.4^2*1.2+{sl_len}*0.45*0.6", 95_000, "(B+0.4)^2 x kedalaman")
item("B.2", "Urugan kembali bekas galian (dipadatkan)", "m3", "=0.6*D{prev}", 60_000, "ASUMSI 60% dari galian")
item("B.3", "Urugan tanah pilihan dipadatkan, pad gudang & dock s.d. dasar sirtu", "m3", "={A_pad}*({ffl}-{t_floor}-{t_sirtu})*1.15", 165_000, "FFL 0.70 - lantai 0.15 - sirtu 0.10 = tebal urugan 0.45 m; faktor susut 1.15; tanah asli ~0.00")
item("B.4", "Lapis sirtu/agregat padat di bawah lantai gudang & dock", "m3", "=({A_floor}+{A_dock})*{t_sirtu}*1.1", 285_000, "")
item("B.5", "Pemadatan subgrade (stamper/roller) pad gudang & dock", "m2", "={A_pad}", 9_000, "")
item("B.6", "Pembentukan kemiringan halaman 0.00 -> +0.60 (cut & fill seimbang + pemadatan)", "m2", "={A_yard}", 22_000, "kemiringan +-2.6% (23 m, naik 0.60 m)")
item("B.7", "Buang sisa galian/tanah lebih (galian - urugan kembali)", "m3", "=D{b1}-D{b2}", 95_000, "sisa = 40% galian")
endsec("B", f)
# koreksi referensi relatif (prev/b1/b2) di bawah

f = sec("C", "PONDASI & BETON STRUKTUR (telapak, pedestal, sloof pengikat)")
item("C.1", "Lantai kerja beton K-100 t=5 cm (telapak + sloof)", "m3", "=({n_main}*({fB}+0.2)^2+{n_wind}*1.2^2+{sl_len}*0.45)*0.05", 1_050_000, "")
item("C.2", "Beton K-300 telapak (22 utama + 8 kolom angin 1.0x1.0x0.35)", "m3", "={n_main}*{fB}^2*{ft}+{n_wind}*1*1*0.35", 1_250_000, "ready mix, cor & rawat")
item("C.3", "Beton K-300 pedestal kolom (utama 0.5x0.5, angin 0.35x0.35)", "m3", "={n_main}*{pd}^2*({fd}-{ft}+{ffl})+{n_wind}*0.35^2*(1.2-0.35+{ffl})", 1_350_000, "dari atas telapak s.d. FFL")
item("C.4", "Beton K-300 sloof pengikat 25/40", "m3", "={sl_len}*0.25*0.4", 1_350_000, "")
item("C.5", "Pembesian telapak (100 kg/m3), pedestal (200), sloof (160)", "kg", "=D{c2}*100+D{c3}*200+D{c4}*160", 17_500, "terpasang")
item("C.6", "Bekisting telapak, pedestal, sloof", "m2", "={n_main}*(4*{fB}*{ft}+4*{pd}*({fd}-{ft}+{ffl}))+{n_wind}*(4*1*0.35+4*0.35*(1.2-0.35+{ffl}))+{sl_len}*2*0.4", 195_000, "")
item("C.7", "Grouting non-shrink under base plate", "bh", "={n_main}+{n_wind}", 450_000, "")
endsec("C", f)

f = sec("D", "STRUKTUR BAJA IWF, GORDING, GIRT & BRACING")
item("D.1", "Kolom + rafter IWF (portal 30 m), kolom angin, pelat sambung - supply, fabrikasi, ereksi", "kg", "={w_iwf}", 21_500, "kolom 500x200x10x16; rafter 600x200x11x17 (hasil analisa)")
item("D.2", "Gording C150x50x20x3.2 galvanis, terpasang", "kg", "={w_pur}", 19_500, "")
item("D.3", "Girt dinding C100x50x20x2.3 galvanis, terpasang", "kg", "={w_girt}", 19_500, "")
item("D.4", "Trekstang D10 + bracing X D20 + turnbuckle", "kg", "={w_rod}", 24_000, "")
item("D.5", "Baut mutu tinggi M20 (sambungan portal)", "bh", "={n_htb}", 45_000, "")
item("D.6", "Angkur M24/M20 L600 + mur + ring", "bh", "={n_ang}", 120_000, "")
item("D.7", "Pengecatan IWF: primer epoksi + finish PU (2 lapis)", "m2", "={a_cat}", 75_000, "22 m2 per ton")
item("D.8", "Ereksi dengan crane (sewa), uji las/visual", "ls", 1, 85_000_000, "crane 25-50 ton +-12 hari")
endsec("D", f)

f = sec("E", "PENUTUP ATAP, DINDING, PINTU & AKSESORI")
item("E.1", "Atap galvalum 0.30 mm warna BIRU (spandek trapesium), termasuk sekrup", "m2", "={roof_a}*(1-{sky})", 105_000, "")
item("E.2", "Atap transparan fiberglass (skylight)", "m2", "={roof_a}*{sky}", 175_000, "")
item("E.3", "Bubungan (ridge cap) galvalum biru", "m'", "={LEN}+2*{ovh}", 120_000, "")
item("E.4", "Flashing & list gable/eave galvalum biru", "m'", "=2*2*({rl}+{ovh}/COS(RADIANS({slope})))+2*{LEN}", 90_000, "")
item("E.5", "Insulasi alumunium foil bubble + kawat ayam di bawah atap", "m2", "={roof_a}", 38_000, "kondensasi/panas")
item("E.6", "Talang galvalum 0.4 mm box + bracket", "m'", "=2*{LEN}", 275_000, "")
item("E.7", "Pipa tegak PVC AW 4\" + elbow/klem", "m'", "={n_dp}*7", 120_000, "")
item("E.8", "Turbine ventilator 24\" di bubungan", "bh", "={LEN}/{bay}", 950_000, "1 per portal-bentang")
item("E.9", "Dinding hebel 10 cm tinggi 2.0 m + plester aci + cat 2 sisi", "m2", "={perim}*{hh}-{op_lo}", 360_000, "kolom praktis & ring balok ikut")
item("E.10", "Dinding spandek galvalum 0.30 biru (di atas hebel s.d. eave + gable)", "m2", "={perim}*({H}-{hh})+{gable_a}-{op_hi}", 95_000, "")
item("E.11", "Rolling door galvanis 3.0 x 3.5 m manual + rel & kunci", "bh", "={n_rd}", 9_000_000, "ASUMSI; motorisasi +Rp 4.5 jt/unit")
item("E.12", "Pintu besi 1.0 x 2.1 (plat 1.2 mm, kusen besi, cat)", "bh", "={n_pb}", 3_800_000, "")
item("E.13", "Pintu darurat besi 1.1 x 2.1 + panic bar", "bh", "={n_pd}", 5_500_000, "ASUMSI rekomendasi")
endsec("E", f)

f = sec("F", "LANTAI CAST (K-300) & LOADING DOCK (+0.70)")
item("F.1", "Plastik cor PE 0.2 mm", "m2", "={A_floor}+{A_dock}", 6_500, "")
item("F.2", "Wiremesh M8-150 (single layer, overlap 15%)", "kg", "=({A_floor}+{A_dock})*{hebel_k}*1.15", 18_500, "")
item("F.3", "Beton K-300 lantai t=15 cm (ready mix + pompa + cor)", "m3", "={A_floor}*{t_floor}*1.03", 1_250_000, "")
item("F.4", "Beton K-300 dock & ramp t=20 cm + tulangan tambahan", "m3", "={A_dock}*0.20*1.03", 1_450_000, "dock +0.70")
item("F.5", "Finishing floor hardener (dry shake) + trowel mesin", "m2", "={A_floor}+{A_dock}", 28_000, "")
item("F.6", "Saw cut + sealant sambungan grid 6 x 6 m", "m'", "=(({LEN}/6-1)*{L}+({L}/6-1)*{LEN})", 35_000, "")
item("F.7", "Curing compound", "m2", "={A_floor}+{A_dock}", 6_000, "")
item("F.8", "Pelindung tepi dock siku L100x100x10 + angkur", "m'", "={dock_len}", 350_000, "")
item("F.9", "Dock bumper karet", "bh", 6, 650_000, "")
item("F.10", "Handrail & anti-slip ramp/tangga dock", "ls", 1, 7_500_000, "")
endsec("F", f)

f = sec("G", "BANGUNAN PENUNJANG (gudang botol 6x12, blok musholla+toilet+pos jaga + dak)")
item("G.1", "Gudang botol: pondasi menerus + sloof", "m'", "=2*(6+12)", 1_150_000, "")
item("G.2", "Gudang botol: lantai beton t=10 cm + wiremesh M6", "m2", "={A_botol}", 285_000, "")
item("G.3", "Gudang botol: dinding hebel 2.0 m + plester/cat", "m2", "=2*(6+12)*2-3*2", 360_000, "")
item("G.4", "Gudang botol: dinding spandek galvalum biru 2.0 m s.d. T=4 m", "m2", "=2*(6+12)*2-3*1", 95_000, "")
item("G.5", "Gudang botol: rangka atap baja ringan + spandek galvalum 0.30 biru", "m2", "={A_botol}*1.15", 365_000, "")
item("G.6", "Gudang botol: pintu double swing spandek 3 x 3 m (rangka hollow)", "bh", 1, 8_500_000, "DWG")
item("G.7", "Blok musholla+toilet+pos: pondasi menerus + sloof", "m'", 52, 1_150_000, "keliling + partisi")
item("G.8", "Blok: kolom & ring balok beton + besi + bekisting (all-in)", "m3", 6, 4_200_000, "")
item("G.9", "Blok: dinding hebel 10 cm T=3.0 m + plester/cat", "m2", "=(2*(11.76+4.75)+15)*3", 360_000, "")
item("G.10", "Blok: DAK beton K-300 t=12 cm", "m3", "={A_blok}*0.12", 1_250_000, "TERAS PLAFON 3 m; dak dipakai dudukan tandon")
item("G.11", "Blok: pembesian dak (150 kg/m3) ", "kg", "=D{g10}*150", 17_500, "")
item("G.12", "Blok: bekisting dak + perancah", "m2", "={A_blok}", 185_000, "")
item("G.13", "Blok: waterproofing + screed kemiringan dak", "m2", "={A_blok}", 110_000, "")
item("G.14", "Blok: lantai keramik 60x60 (toilet anti-slip) + dinding keramik toilet", "m2", "={A_blok}+20", 330_000, "")
item("G.15", "Blok: plafon (teras/pos/musholla)", "m2", "={A_blok}", 155_000, "")
item("G.16", "Blok: kusen + pintu (5 set) & jendela alumunium (4 set)", "ls", 1, 24_000_000, "")
endsec("G", f)

f = sec("H", "INSTALASI LISTRIK & PENERANGAN")
item("H.1", "Lampu highbay LED 100 W IP65 + hanger/rantai", "bh", "={n_hb}", 850_000, "")
item("H.2", "Instalasi titik lampu (conduit, kabel NYM 3x2.5, aksesori) ", "titik", "={n_hb}", 450_000, "")
item("H.3", "Saklar tunggal IP55 + box", "bh", "={n_sw}", 145_000, "bank S1/S2 lihat gambar")
item("H.4", "Lampu emergency LED 3 jam", "bh", "={n_em}", 380_000, "")
item("H.5", "Lampu EXIT LED", "bh", "={n_ex}", 520_000, "")
item("H.6", "Stop kontak 16 A IP55 pada kolom + instalasi", "bh", "={n_sk}", 650_000, "")
item("H.7", "Stop kontak industri 3P+N+E 32 A + MCB + instalasi", "bh", "={n_3p}", 3_800_000, "")
item("H.8", "Kabel NYM 3x2.5 (home run + antar lampu), PVC conduit/klem", "m", "={n_circ}*({avg_home}+{row_len})*1.1", 38_000, "")
item("H.9", "Kabel feeder NYY 4x16 (kWh -> MDP -> LP-1)", "m", 60, 185_000, "")
item("H.10", "Kabel feeder NYY 4x6 ke blok penunjang & pompa", "m", 70, 95_000, "")
item("H.11", "Panel MDP 3P 40 A + proteksi", "unit", 1, 12_500_000, "")
item("H.12", "Panel LP-1 gudang (12 MCB) + LP-2 penunjang", "unit", 2, 5_000_000, "")
item("H.13", "Instalasi listrik blok penunjang & gudang botol (titik lampu, SK, AC)", "m2", "={A_blok}+{A_botol}", 350_000, "")
item("H.14", "Grounding (3 elektroda Cu) + penghantar penyalur petir baja", "ls", 1, 28_000_000, "")
item("H.15", "Pengujian, sertifikasi SLO & komisioning", "ls", 1, 8_000_000, "SLO/biaya PLN di luar RAB")
endsec("H", f)

f = sec("I", "AIR BERSIH, AIR KOTOR, TANDON & DRAINASE")
item("I.1", "Tandon atas HDPE 1,100 L x 2 + dudukan baja di dak", "bh", 2, 2_150_000, "")
item("I.2", "Dudukan/rangka tandon & tangga monyet", "ls", 1, 5_500_000, "")
item("I.3", "Tandon bawah HDPE 3,100 L + penutup", "bh", 1, 6_800_000, "")
item("I.4", "Pompa transfer 0.75 kW + float switch + kontrol", "set", 1, 5_150_000, "")
item("I.5", "Sumur bor 60 m + pompa submersible (opsional; hapus jika PDAM)", "ls", 1, 38_000_000, "ASUMSI sumber air")
item("I.6", "Pipa PVC AW 1\" & 3/4\" + fitting/kran distribusi", "ls", 1, 11_000_000, "")
item("I.7", "WC duduk 2 + wastafel 2 + shower/jet 2", "set", 2, 4_800_000, "")
item("I.8", "Kran wudhu 4 + kran taman 3 + floor drain 4", "ls", 1, 6_300_000, "")
item("I.9", "Pipa air kotor/kotoran PVC 4\", 3\", 2\" + bak kontrol 3", "ls", 1, 12_400_000, "")
item("I.10", "Septic tank 4.5 m3 (beton pracetak) + sumur resapan o1.2 x 3 m", "ls", 1, 21_000_000, "")
item("I.11", "U-ditch beton pracetak 40x50 keliling + penghubung ke saluran", "m'", "=2*{LEN}+{L}+30", 720_000, "sisa lahan 1.5 m dari dinding")
endsec("I", f)

f = sec("J", "PROTEKSI KEBAKARAN & K3 PERMANEN")
item("J.1", "APAR powder ABC 6 kg + braket + tanda", "bh", "={n_apar}", 650_000, "")
item("J.2", "Rambu K3/evakuasi/marka lantai", "ls", 1, 5_500_000, "")
item("J.3", "Kotak P3K, titik kumpul", "ls", 1, 2_500_000, "")
endsec("J", f)

f = sec("K", "PERKERASAN HALAMAN (JALAN COR BETON)")
item("K.1", "Sirtu padat t=15 cm", "m3", "={A_yard}*0.15*1.1", 285_000, "")
item("K.2", "Plastik cor + wiremesh M10-150", "kg", "={A_yard}*8.22*1.15", 18_000, "")
item("K.3", "Beton K-300 t=20 cm (ready mix)", "m3", "={A_yard}*{t_yard}*1.03", 1_250_000, "")
item("K.4", "Saw cut + sealant + curing + marka parkir", "ls", 1, 12_000_000, "")
endsec("K", f)

# --- perbaiki referensi relatif {prev}/{b1}/... dengan alamat baris nyata
def find_row(no):
    for row in wsR.iter_rows(min_row=5, max_col=1):
        if row[0].value == no: return row[0].row
for rowcells in wsR.iter_rows(min_row=5, min_col=4, max_col=4):
    c = rowcells[0]
    if isinstance(c.value, str) and "D{" in c.value:
        v = c.value
        import re
        def rep(m):
            key = m.group(1)
            mp = {"prev": find_row("B.1"), "b1": find_row("B.1"), "b2": find_row("B.2"), "c2": find_row("C.2"), "c3": find_row("C.3"), "c4": find_row("C.4"), "g10": find_row("G.10")}
            return f"D{mp[key]}"
        c.value = re.sub(r"D\{(\w+)\}", rep, v)
wsR.freeze_panes = "A5"

# =============== REKAP ===============
wsK = wb.create_sheet("REKAP", 0); setup(wsK)
title(wsK, "REKAPITULASI RAB - GUDANG 30 x 60 m, STRUKTUR IWF, ATAP PELANA GALVALUM 0.30 BIRU", "Lokasi: PKS Semarang (DWG owner). Status: ESTIMASI AWAL / WIP - bukan dokumen persetujuan, bukan untuk konstruksi.")
hdr(wsK, 4, ["Kode", "Uraian", "Jumlah (Rp)", "% dari subtotal", "Rp / m2 gudang"], [8, 70, 22, 16, 20])
rr = 5
for code, name, _ in secs:
    wsK.cell(rr, 1, code).font = N; wsK.cell(rr, 2, name).font = N
    c = wsK.cell(rr, 3, f"={SUBT[code]}"); c.number_format = RP; c.font = N
    rr += 1
last = rr - 1
for i in range(5, last + 1):
    c = wsK.cell(i, 4, f"=C{i}/$C${last+1}"); c.number_format = '0.0%'
    c = wsK.cell(i, 5, f"=C{i}/{R('A_floor')}"); c.number_format = RP
    for j in range(1, 6): wsK.cell(i, j).border = BOX
def line(row, label, formula, bold=False, fmt=RP):
    wsK.cell(row, 2, label).font = B if bold else N; c = wsK.cell(row, 3, formula); c.number_format = fmt; c.font = B if bold else N
    c2 = wsK.cell(row, 5, f"=C{row}/{R('A_floor')}"); c2.number_format = RP
    for j in range(1, 6): wsK.cell(row, j).border = BOX
    if bold:
        for j in range(1, 6): wsK.cell(row, j).fill = SUB
s = last + 1
line(s, "SUBTOTAL A-K", f"=SUM(C5:C{last})", True)
wsK.cell(s + 1, 2, "Overhead & profit kontraktor").font = N; c = wsK.cell(s + 1, 4, 0.10); c.font = INP; c.number_format = '0%'
line(s + 1, "Overhead & profit kontraktor", f"=C{s}*D{s+1}")
wsK.cell(s + 2, 4, 0.05).font = INP; wsK.cell(s + 2, 4).number_format = '0%'
line(s + 2, "Biaya tak terduga / eskalasi", f"=C{s}*D{s+2}")
line(s + 3, "TOTAL SEBELUM PPN", f"=C{s}+C{s+1}+C{s+2}", True)
wsK.cell(s + 4, 4, 0.11).font = INP; wsK.cell(s + 4, 4).number_format = '0%'
line(s + 4, "PPN", f"=C{s+3}*D{s+4}")
line(s + 5, "TOTAL RAB (incl. PPN)", f"=C{s+3}+C{s+4}", True)
line(s + 6, "DIBULATKAN", f"=ROUND(C{s+5},-6)", True)
wsK.cell(s + 8, 2, "Rp per m2 luas gudang (1,800 m2), setelah PPN").font = N
c = wsK.cell(s + 8, 3, f"=C{s+5}/{R('A_floor')}"); c.number_format = RP
wsK.cell(s + 9, 2, "Tonase baja IWF utama / rasio kg per m2 gudang").font = N
c = wsK.cell(s + 9, 3, f"={R('w_iwf')}/1000"); c.number_format = '0.0" ton"'
c = wsK.cell(s + 9, 4, f"={R('w_iwf')}/{R('A_floor')}"); c.number_format = '0.0" kg/m2"'
wsK.cell(s + 11, 2, "Estimasi kasar (±20-25%). Tidak termasuk: lahan, perizinan (PBG/SLF), sambungan PLN & PDAM, CCTV/IT, rak/forklift, kanopi dock, hydrant/sprinkler, pagar & gerbang, finishing interior blok selain item tercantum.").font = NOTE
wsK.cell(s + 11, 2).alignment = Alignment(wrap_text=True); wsK.row_dimensions[s + 11].height = 45

# =============== CATATAN ===============
wsN = wb.create_sheet("CATATAN"); setup(wsN)
title(wsN, "CATATAN, ASUMSI, EKSKLUSI & HAL YANG PERLU DIPUTUSKAN")
wsN.column_dimensions["A"].width = 6; wsN.column_dimensions["B"].width = 150
notes = [
 "STATUS: estimasi awal / WIP. Bukan persetujuan struktur atau perhitungan; wajib ditinjau & disetujui ahli struktur/MEP berlisensi sebelum konstruksi.",
 "SUMBER GEOMETRI: DWG owner 'PKS Semarang' (gudang 30x60 m, dock 27x2.4 m, 10 bay parkir/truk, gudang botol 6x12, blok musholla/toilet/pos jaga, akses+ramp). Arah utara tidak tercantum di DWG.",
 "PERMINTAAN OWNER: tinggi sisi 6 m (dari FFL), struktur IWF, atap pelana galvalum 0.30 mm biru, lantai cor, halaman 0.00 -> +0.60, dock +0.70, lantai gudang +0.70, 50 lampu highbay 100 W (DWG).",
 "INTERPRETASI ELEVASI: jalan 0.00; halaman cor landai naik ke +0.60 di muka dock; dock + lantai gudang +0.70. Pad diurug s.d. +0.70.",
 "ASUMSI STRUKTUR: portal 30 m, jarak 6 m, 11 portal; kemiringan 10 deg; BJ37; DL 0.30, LL 0.58 kN/m2, q angin 0.50 kN/m2; sendi di dasar; qa tanah 100 kPa. Wajib: sondir/boring, perhitungan SNI 1726/1727/1729 lengkap, desain sambungan & pondasi.",
 "THRUST PORTAL: H terfaktor +-72 kN per kolom ditahan sloof pengikat melintang 25/40 (4D16 min) + pelat lantai; alternatif tiang bor/tie rod bila tanah lunak.",
 "LUX: 50 x 100 W x 150 lm/W x UF 0.6 x MF 0.8 / 1,800 m2 = 200 lux. Lampu digantung +-6.0 m dari FFL. Min 100 lux terpenuhi dengan 25 lampu.",
 "SAKLAR: bank S1 (L1-L5, 25 lampu) dekat pintu besi depan; bank S2 (L6-L10) dekat pintu darurat belakang kiri. Stop kontak pada kolom tiap 12 m; 2 stop kontak industri 3P di dock.",
 "TANDON: atas 2 x 1,100 L di atas dak blok toilet (+3.0), bawah 3,100 L; pompa transfer. Sumber air & jumlah pengguna ASUMSI.",
 "SEPTIC: 4.5 m3 + sumur resapan; cek permeabilitas tanah & jarak ke sumur bor (>= 10 m).",
 "DAK: dak beton t=12 cm hanya pada blok musholla/toilet/pos jaga (dudukan tandon). Gudang utama tanpa dak (atap baja).",
 "ASUMSI pintu: 3 rolling door 3.0x3.5, 1 pintu besi, 2 pintu darurat belakang (tambahan, rekomendasi jalur evakuasi).",
 "HARGA: ASUMSI harga pasar Semarang 2026 (upah+bahan), belum survei vendor / HSPK. Ganti sel biru kolom E sheet RAB.",
 "BATAS LAHAN: dinding kiri & belakang gudang berimpit garis dalam lahan (sisa 1.5 m ke batas lahan) -> overstek 0.5 m & U-ditch 0.4 m muat; cek sempadan/izin.",
 "TIDAK TERMASUK: lahan, PBG/SLF/AMDAL, sambungan PLN/PDAM, CCTV/fire alarm/sprinkler/hydrant, rak, forklift, kanopi dock, pagar/gerbang/pos finishing mewah, pajak lain.",
 "SARAN YANG ANDA MUNGKIN BELUM PIKIRKAN: (1) sondir; (2) ventilasi/turbine + skylight; (3) talang & saluran keliling; (4) jalur evakuasi 2 pintu darurat; (5) APAR/hydrant sesuai Damkar; (6) grounding+penangkal petir; (7) kapasitas rak vs tebal lantai/wiremesh; (8) kanopi dock.",
]
for i, t in enumerate(notes, 1):
    wsN.cell(3 + i, 1, i).font = N; c = wsN.cell(3 + i, 2, t); c.font = N; c.alignment = Alignment(wrap_text=True, vertical="top"); wsN.row_dimensions[3 + i].height = 32
for ws_ in wb:
    for row_ in ws_.iter_rows():
        for c_ in row_:
            if isinstance(c_.value, str) and c_.value.startswith("=") and "{" in c_.value: raise SystemExit(f"unresolved {ws_.title}!{c_.coordinate}: {c_.value}")
wb._sheets = [wb["REKAP"], wb["RAB"], wb["PARAM"], wb["STRUKTUR"], wb["LISTRIK"], wb["AIR"], wb["CATATAN"]]
wb.save(OUT)
print("saved", OUT)
