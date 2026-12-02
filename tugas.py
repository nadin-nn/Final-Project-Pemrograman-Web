import streamlit as st
import pandas as pd
import geopandas as gpd
import plotly.express as px
import io


# =====================================
# 1. KONFIGURASI HALAMAN
# =====================================

st.set_page_config(
    page_title="Jelajah Jateng",
    page_icon="🌏",
    layout="wide"
)


# =====================================
# 2. CSS LAYOUT RAPI & RESPONSIF
# =====================================

st.markdown("""
<style>

/* Sembunyikan header bawaan Streamlit */
header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Latar belakang utama */
.stApp {
    background-color: #F5F2E9;
}

/* Kontainer utama */
.block-container {
    width: 100%;
    max-width: 1280px;
    padding-top: 5rem;
    padding-bottom: 2.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
    box-sizing: border-box;
}

div[data-testid="stVerticalBlock"] {
    min-width: 0;
}

h1, h2, h3, p {
    overflow-wrap: break-word;
    word-wrap: break-word;
}

/* =====================================
   NAVBAR FIXED
===================================== */

.navbar-jelajah {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    z-index: 999999;
    background-color: rgba(23, 61, 50, 0.97);
    backdrop-filter: blur(8px);
    padding: 13px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.14);
    box-sizing: border-box;
}

.navbar-brand {
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 0.4px;
    white-space: nowrap;
}

.navbar-menu {
    display: flex;
    align-items: center;
    gap: 20px;
}

.navbar-menu a {
    color: #E7EFE5 !important;
    text-decoration: none !important;
    font-size: 13.5px;
    font-weight: 600;
    white-space: nowrap;
    transition: color 0.2s ease;
}

.navbar-menu a:hover {
    color: #D6A441 !important;
}

.nav-target {
    scroll-margin-top: 78px;
}

/* =====================================
   HERO BANNER RINGKAS
===================================== */

.hero-jelajah {
    background: linear-gradient(135deg, #173D32 0%, #235343 60%, #2F7453 100%);
    color: #FFFFFF;
    padding: 26px 30px;
    border-radius: 16px;
    margin-bottom: 16px;
    box-shadow: 0 6px 20px rgba(23, 61, 50, 0.12);
    border-bottom: 3px solid #D6A441;
}

.hero-top-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 10px;
}

.hero-badge {
    display: inline-block;
    background-color: rgba(214, 164, 65, 0.2);
    border: 1px solid #D6A441;
    color: #F7DC94;
    padding: 3px 12px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.3px;
}

.hero-meta-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.meta-chip {
    background-color: rgba(255, 255, 255, 0.12);
    color: #E7EFE5;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 600;
}

.hero-jelajah h1 {
    color: #FFFFFF !important;
    margin: 0 0 6px 0 !important;
    font-size: 27px;
    font-weight: 800 !important;
    line-height: 1.25;
}

.hero-jelajah p {
    color: #E7EFE5;
    font-size: 13.8px;
    line-height: 1.55;
    max-width: 780px;
    margin: 0;
}

/* =====================================
   PANEL FILTER PERIODE TERPADU
===================================== */

.filter-info-box {
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 2px 2px 6px 2px;
}

.filter-info-title {
    font-size: 14px;
    font-weight: 800;
    color: #173D32;
    margin-bottom: 2px;
}

.filter-info-sub {
    font-size: 12.5px;
    color: #55715F;
    line-height: 1.4;
}

/* Styling radio sebagai pill bar */
div[data-testid="stRadio"] > div[role="radiogroup"] {
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-start;
    width: fit-content;
    max-width: 100%;
    gap: 6px;
    background-color: #FFFFFF;
    padding: 6px;
    border-radius: 12px;
    border: 1px solid #D5E2D3;
}

div[data-testid="stRadio"] div[role="radiogroup"] label {
    background-color: #F4F7F3;
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 6px 14px;
    margin: 0 !important;
    cursor: pointer;
    transition: all 0.15s ease;
}

div[data-testid="stRadio"] div[role="radiogroup"] label > div:first-child {
    display: none !important;
}

div[data-testid="stRadio"] div[role="radiogroup"] label p {
    font-size: 13px !important;
    font-weight: 700 !important;
    color: #244B3B !important;
    margin: 0 !important;
}

div[data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background-color: #E7EFE5;
    border-color: #9CC9A7;
}

div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
    background-color: #173D32 !important;
    border-color: #173D32 !important;
    box-shadow: 0 2px 6px rgba(23, 61, 50, 0.18);
}

div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p {
    color: #FFFFFF !important;
}

/* =====================================
   KARTU KPI SERAGAM (4 KOLOM -> 2x2 HP)
===================================== */

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin-top: 12px;
    margin-bottom: 18px;
}

.kpi-card {
    background-color: #FFFFFF;
    border: 1px solid #DFE7DD;
    border-radius: 14px;
    padding: 16px 18px;
    box-shadow: 0 2px 8px rgba(23, 61, 50, 0.04);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(23, 61, 50, 0.08);
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 8px;
}

.kpi-title {
    font-size: 12.5px;
    font-weight: 700;
    color: #55715F;
}

.kpi-icon-badge {
    width: 28px;
    height: 28px;
    border-radius: 8px;
    background-color: #E7EFE5;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
}

.kpi-value {
    font-size: 24px;
    font-weight: 800;
    color: #173D32;
    line-height: 1.2;
    margin-bottom: 6px;
    overflow-wrap: anywhere;
}

.kpi-sub {
    font-size: 11.5px;
    font-weight: 600;
    color: #55715F;
}

.kpi-sub.up {
    color: #15803D;
}

.kpi-sub.down {
    color: #B91C1C;
}

/* =====================================
   PANEL EKSPLORASI & ANALISIS SIMETRIS
===================================== */

.hub-header {
    margin-bottom: 12px;
}

.hub-title {
    font-size: 16px;
    font-weight: 800;
    color: #173D32;
    margin-bottom: 3px;
}

.hub-desc {
    font-size: 12.8px;
    color: #55715F;
    line-height: 1.45;
}

div[data-testid="stButton"] > button {
    background-color: #FFFFFF;
    color: #173D32;
    border: 1px solid #D5E2D3;
    border-left: 4px solid #327C59;
    border-radius: 12px;
    padding: 13px 16px;
    min-height: 70px;
    width: 100%;
    box-shadow: 0 2px 6px rgba(23, 61, 50, 0.04);
    transition: all 0.18s ease;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    justify-content: center;
    text-align: left;
}

div[data-testid="stButton"] > button:hover {
    background-color: #173D32;
    color: #FFFFFF;
    border-color: #173D32;
    border-left: 4px solid #D6A441;
    transform: translateX(3px);
    box-shadow: 0 6px 14px rgba(23, 61, 50, 0.14);
}

div[data-testid="stButton"] > button:hover p {
    color: #FFFFFF !important;
}

div[data-testid="stButton"] > button p {
    font-size: 13.5px;
    line-height: 1.4;
    margin: 0;
}

/* Tombol aksi ringkas di dalam jendela modal */
div[data-testid="stDialog"] div[data-testid="stButton"] > button {
    min-height: 38px !important;
    padding: 6px 14px !important;
    border-left: 1px solid #D5E2D3 !important;
    border-radius: 10px !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: center !important;
    text-align: center !important;
}

div[data-testid="stDialog"] div[data-testid="stButton"] > button:hover {
    transform: none !important;
    border-left: 1px solid #173D32 !important;
}

div[data-testid="stDialog"] div[data-testid="stButton"] > button p {
    font-size: 12.8px !important;
    font-weight: 700 !important;
}

/* =====================================
   CONTAINER, MODAL & KOMPONEN LAIN
===================================== */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #E7EFE5;
    border: 1px solid #D5E2D3;
    border-radius: 16px;
    padding: 14px;
    box-shadow: 0 2px 8px rgba(23, 61, 50, 0.05);
}

div[data-testid="stDialog"] div[role="dialog"] {
    background-color: #F5F2E9;
    border-radius: 18px;
    border-top: 4px solid #173D32;
    max-width: 960px !important;
    width: 94vw !important;
}

.stDownloadButton > button {
    background-color: #327C59;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.55rem 1.2rem;
}

.stDownloadButton > button:hover {
    background-color: #173D32;
    color: #FFFFFF;
}

.insight-box {
    background-color: #FFFFFF;
    border: 1px solid #D5E2D3;
    border-left: 4px solid #D6A441;
    border-radius: 10px;
    padding: 11px 15px;
    margin-top: 10px;
    color: #173D32;
    font-size: 13.2px;
    line-height: 1.5;
}

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E1E8DF;
    border-left: 4px solid #327C59;
    padding: 14px;
    border-radius: 10px;
    min-width: 0;
}

div[data-testid="stPlotlyChart"],
div[data-testid="stDataFrame"] {
    width: 100% !important;
    max-width: 100% !important;
    min-width: 0 !important;
}

/* Footer */
.footer-jelajah {
    background-color: #173D32;
    color: #E7EFE5;
    padding: 22px 26px;
    border-radius: 16px;
    margin-top: 22px;
    border-top: 3px solid #D6A441;
}

.footer-jelajah h4 {
    color: #FFFFFF !important;
    margin: 0 0 6px 0;
    font-size: 15px;
}

.footer-jelajah p {
    font-size: 12.5px;
    line-height: 1.65;
    margin: 0 0 8px 0;
    color: #D5E2D3;
}

.footer-jelajah a {
    color: #F7DC94 !important;
    text-decoration: underline;
}

.footer-copy {
    margin-top: 10px;
    padding-top: 10px;
    border-top: 1px solid rgba(255, 255, 255, 0.15);
    font-size: 11.5px;
    font-weight: 600;
    color: #D6A441;
}

/* =====================================
   RESPONSIVE TABLET & HP
===================================== */

@media (max-width: 992px) {
    .block-container {
        padding-left: 1.4rem;
        padding-right: 1.4rem;
    }
}

@media (max-width: 768px) {
    .block-container {
        padding-top: 6rem;
        padding-left: 0.9rem;
        padding-right: 0.9rem;
    }

    .navbar-jelajah {
        padding: 10px 14px;
        flex-direction: column;
        align-items: flex-start;
        gap: 6px;
    }

    .navbar-brand {
        font-size: 15.5px;
    }

    .navbar-menu {
        width: 100%;
        gap: 14px;
        overflow-x: auto;
        white-space: nowrap;
        flex-wrap: nowrap;
    }

    .navbar-menu a {
        font-size: 12px;
    }

    .hero-jelajah {
        padding: 20px 18px;
        border-radius: 14px;
    }

    .hero-jelajah h1 {
        font-size: 21px;
    }

    .hero-jelajah p {
        font-size: 13px;
    }

    /* Grid KPI 2x2 di HP */
    .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 10px;
    }

    .kpi-card {
        padding: 13px 14px;
    }

    .kpi-value {
        font-size: 19px;
    }

    .kpi-title {
        font-size: 11.8px;
    }

    div[data-testid="stButton"] > button {
        min-height: 62px;
        padding: 11px 14px;
    }
}

@media (max-width: 400px) {
    .kpi-value {
        font-size: 17px;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. NAVBAR
# =====================================

st.html("""
<div class="navbar-jelajah">
    <div class="navbar-brand">🌿 JELAJAH JATENG</div>
    <div class="navbar-menu">
        <a href="#beranda">Beranda</a>
        <a href="#ringkasan">Ringkasan</a>
        <a href="#peta-wisata">Peta</a>
        <a href="#peringkat-sebaran">Peringkat & Sebaran</a>
        <a href="#hub-fitur">Menu Lainnya</a>
        <a href="#sumber">Sumber Data</a>
    </div>
</div>
""")


# =====================================
# 4. MEMBACA & VALIDASI DATA
# =====================================

@st.cache_data
def load_data():
    df = pd.read_excel("dataset gabungan jelajah jateng.xlsx")
    gdf = gpd.read_file("geojeson_jateng_batas_kabkota.geojson")
    return df, gdf


try:
    with st.spinner("Memuat data pariwisata..."):
        df, gdf = load_data()
except Exception as e:
    st.error(
        f"Gagal memuat data: {e}. "
        "Pastikan file Excel dan GeoJSON tersedia di folder project."
    )
    st.stop()

df.columns = df.columns.str.strip()

kolom_wajib = [
    "Kabupaten/kota",
    "Tahun",
    "Wisatawan nusantara",
    "Wisatawan mancanegara",
    "Total pengunjung",
    "Jumlah akomodasi",
    "Jumlah kamar",
    "Jumlah tempat tidur",
    "Tingkat penghunian kamar"
]

kolom_tidak_ada = [k for k in kolom_wajib if k not in df.columns]
if kolom_tidak_ada:
    st.error(f"Kolom berikut tidak ditemukan dalam dataset: {kolom_tidak_ada}")
    st.stop()

jumlah_data_awal = len(df)
jumlah_duplikat = df.duplicated().sum()
df = df.drop_duplicates().copy()

kolom_numerik = [
    "Tahun",
    "Wisatawan nusantara",
    "Wisatawan mancanegara",
    "Total pengunjung",
    "Jumlah akomodasi",
    "Jumlah kamar",
    "Jumlah tempat tidur",
    "Tingkat penghunian kamar"
]

for kolom in kolom_numerik:
    df[kolom] = pd.to_numeric(df[kolom], errors="coerce")

missing_sebelum = df[kolom_wajib].isnull().sum()
jumlah_missing = int(df[kolom_wajib].isnull().any(axis=1).sum())

df = df.dropna(subset=kolom_wajib).copy()
jumlah_data_bersih = len(df)
jumlah_data_dihapus = jumlah_data_awal - jumlah_data_bersih

if df.empty:
    st.error("Tidak ada data yang tersisa setelah proses pembersihan.")
    st.stop()

if df.duplicated(subset=["Kabupaten/kota", "Tahun"]).sum() > 0:
    st.error("Ditemukan data ganda pada kabupaten/kota dan tahun yang sama.")
    st.stop()

kolom_jumlah = [
    "Wisatawan nusantara",
    "Wisatawan mancanegara",
    "Total pengunjung",
    "Jumlah akomodasi",
    "Jumlah kamar",
    "Jumlah tempat tidur"
]

if (df[kolom_jumlah] < 0).any().any():
    st.error("Ditemukan nilai negatif pada kolom jumlah.")
    st.stop()

df["kode_wilayah"] = (
    df["Kabupaten/kota"]
    .astype(str)
    .str.extract(r"(\d{4})")[0]
)
df["kode_wilayah"] = (
    df["kode_wilayah"].str[:2] + "." + df["kode_wilayah"].str[2:]
)
gdf["code"] = gdf["code"].astype(str).str.strip()

if df["kode_wilayah"].isna().any():
    st.error("Terdapat kabupaten/kota yang kode wilayahnya gagal diambil.")
    st.stop()

kode_tidak_cocok = set(df["kode_wilayah"].dropna()) - set(gdf["code"].dropna())
if kode_tidak_cocok:
    st.error(f"Kode wilayah tidak cocok dengan GeoJSON: {sorted(kode_tidak_cocok)}")
    st.stop()

if gdf["code"].duplicated().any():
    st.error("Ditemukan kode wilayah duplikat pada GeoJSON.")
    st.stop()

df["Tahun"] = df["Tahun"].astype(int)
tahun_urut = sorted(df["Tahun"].unique().tolist())

df["Nama_Daerah"] = (
    df["Kabupaten/kota"]
    .astype(str)
    .str.replace(r"^\s*[\d.]+\s*[-–—:]?\s*", "", regex=True)
    .str.strip()
)

pilihan_variabel = {
    "Total Pengunjung": "Total pengunjung",
    "Wisatawan Nusantara": "Wisatawan nusantara",
    "Wisatawan Mancanegara": "Wisatawan mancanegara",
    "Jumlah Akomodasi": "Jumlah akomodasi",
    "Jumlah Kamar": "Jumlah kamar",
    "Jumlah Tempat Tidur": "Jumlah tempat tidur",
    "Tingkat Penghunian Kamar (TPK)": "Tingkat penghunian kamar"
}


# =====================================
# 5. JENDELA MODAL (@st.dialog)
# =====================================

@st.dialog("📋 Tabel Data Pariwisata & Unduh Excel", width="large")
def dialog_tabel_data():
    mode_tabel = st.radio(
        "Tampilkan data berdasarkan:",
        ["Tahun", "Kabupaten/Kota"],
        horizontal=True,
        key="dlg_mode_tabel"
    )

    if mode_tabel == "Tahun":
        tahun_tabel = st.selectbox(
            "Pilih Tahun:",
            ["Seluruh Tahun"] + tahun_urut,
            key="dlg_tahun_tabel"
        )
        if tahun_tabel == "Seluruh Tahun":
            data_tabel = df.copy()
            judul_tabel = f"Data Pariwisata Tahun {min(tahun_urut)}–{max(tahun_urut)}"
            nama_file = f"data_pariwisata_{min(tahun_urut)}-{max(tahun_urut)}.xlsx"
        else:
            data_tabel = df[df["Tahun"] == tahun_tabel].copy()
            judul_tabel = f"Data Pariwisata Tahun {int(tahun_tabel)}"
            nama_file = f"data_pariwisata_{int(tahun_tabel)}.xlsx"
    else:
        wilayah_tabel = st.selectbox(
            "Pilih Kabupaten/Kota:",
            sorted(df["Nama_Daerah"].unique().tolist()),
            key="dlg_wilayah_tabel"
        )
        data_tabel = df[df["Nama_Daerah"] == wilayah_tabel].copy()
        judul_tabel = f"Data Pariwisata {wilayah_tabel} ({min(tahun_urut)}–{max(tahun_urut)})"
        nama_file = f"data_pariwisata_{wilayah_tabel.lower().replace(' ', '_')}.xlsx"

    data_tabel = data_tabel.sort_values(["Tahun", "Kabupaten/kota"]).drop(
        columns=["kode_wilayah", "Nama_Daerah"]
    )

    st.subheader(judul_tabel)
    st.dataframe(
        data_tabel,
        use_container_width=True,
        hide_index=True,
        height=370,
        column_config={
            "Tahun": st.column_config.NumberColumn("Tahun", format="%d"),
            "Wisatawan nusantara": st.column_config.NumberColumn("Wisnus", format="%d"),
            "Wisatawan mancanegara": st.column_config.NumberColumn("Wisman", format="%d"),
            "Total pengunjung": st.column_config.NumberColumn("Total Pengunjung", format="%d"),
            "Jumlah akomodasi": st.column_config.NumberColumn("Akomodasi", format="%d"),
            "Jumlah kamar": st.column_config.NumberColumn("Kamar", format="%d"),
            "Jumlah tempat tidur": st.column_config.NumberColumn("Tempat Tidur", format="%d"),
            "Tingkat penghunian kamar": st.column_config.ProgressColumn(
                "TPK (%)", format="%.2f%%", min_value=0, max_value=100
            )
        }
    )

    st.caption(f"Total data ditampilkan: {len(data_tabel)} baris")

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        data_tabel.to_excel(writer, index=False, sheet_name="Data Pariwisata")

    st.download_button(
        label="📥 Download Data Excel",
        data=output.getvalue(),
        file_name=nama_file,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="dlg_dl_excel"
    )


@st.dialog("🔍 Audit Kualitas dan Pembersihan Data", width="large")
def dialog_kualitas_data():
    st.write("Ringkasan proses validasi dan pembersihan dataset sebelum visualisasi:")

    c1, c2, c3 = st.columns(3)
    c1.metric("Data Awal", f"{jumlah_data_awal:,}")
    c2.metric("Duplikat Dihapus", f"{jumlah_duplikat:,}")
    c3.metric("Data Bersih", f"{jumlah_data_bersih:,}")

    st.write("**Jumlah missing value sebelum penanganan:**")
    st.dataframe(
        missing_sebelum.rename("Jumlah Missing Value"),
        use_container_width=True
    )

    st.caption(
        f"Baris mengandung missing value: {jumlah_missing:,} | "
        f"Total baris dihapus: {jumlah_data_dihapus:,}. "
        "Baris kosong pada kolom wajib dihapus tanpa imputasi nol."
    )


@st.dialog("📈 Analisis Tren Wisatawan Jawa Tengah", width="large")
def dialog_perkembangan():
    data_tren = df.groupby("Tahun")[[
        "Total pengunjung",
        "Wisatawan nusantara",
        "Wisatawan mancanegara"
    ]].sum().reset_index()

    pilihan_tren = {
        "Total Pengunjung": "Total pengunjung",
        "Wisatawan Nusantara": "Wisatawan nusantara",
        "Wisatawan Mancanegara": "Wisatawan mancanegara"
    }

    variabel_tren = st.selectbox(
        "Pilih kategori wisatawan:",
        list(pilihan_tren.keys()),
        key="dlg_pilihan_tren"
    )
    kolom_tren = pilihan_tren[variabel_tren]

    fig_tren = px.line(
        data_tren,
        x="Tahun",
        y=kolom_tren,
        markers=True,
        text=kolom_tren,
        title=f"Tren {variabel_tren} ({min(tahun_urut)}–{max(tahun_urut)})",
        labels={"Tahun": "Tahun", kolom_tren: "Jumlah Pengunjung"}
    )

    fig_tren.update_traces(
        line=dict(color="#173D32", width=3.5),
        marker=dict(
            size=10,
            color="#D6A441",
            line=dict(width=2, color="#173D32")
        ),
        texttemplate="%{text:,.0f}",
        textposition="top center",
        hovertemplate="<b>Tahun %{x}</b><br>Jumlah: %{y:,.0f} orang<extra></extra>"
    )

    nilai_maks_tren = data_tren[kolom_tren].max()
    fig_tren.update_layout(
        height=380,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.7)",
        font=dict(color="#173D32"),
        xaxis=dict(dtick=1, gridcolor="rgba(0,0,0,0)"),
        yaxis=dict(
            title="Jumlah Wisatawan",
            range=[0, nilai_maks_tren * 1.18 if nilai_maks_tren > 0 else 10],
            gridcolor="#D5E2D3"
        )
    )

    with st.container(border=True):
        st.plotly_chart(fig_tren, use_container_width=True)

    tahun_awal = int(data_tren.iloc[0]["Tahun"])
    tahun_akhir = int(data_tren.iloc[-1]["Tahun"])
    nilai_awal = data_tren.iloc[0][kolom_tren]
    nilai_akhir = data_tren.iloc[-1][kolom_tren]
    tahun_tertinggi = data_tren.loc[data_tren[kolom_tren].idxmax()]
    tahun_terendah = data_tren.loc[data_tren[kolom_tren].idxmin()]

    if nilai_awal != 0:
        perubahan = ((nilai_akhir - nilai_awal) / nilai_awal) * 100
        ket_ubah = (
            f"meningkat sebesar {perubahan:.2f}%"
            if perubahan >= 0
            else f"menurun sebesar {abs(perubahan):.2f}%"
        )
    else:
        ket_ubah = "tidak dapat dihitung persentasenya"

    st.info(
        f"**Insight:** Jumlah {variabel_tren.lower()} pada tahun {tahun_akhir} "
        f"{ket_ubah} dibandingkan tahun {tahun_awal}. Puncak tertinggi terjadi "
        f"pada tahun {int(tahun_tertinggi['Tahun'])} ({tahun_tertinggi[kolom_tren]:,.0f}), "
        f"sedangkan terendah pada tahun {int(tahun_terendah['Tahun'])} "
        f"({tahun_terendah[kolom_tren]:,.0f})."
    )


def _tambah_slot_daerah(daftar_prioritas, maks_slot=6):
    jml = st.session_state.get("komp_jumlah_daerah", 2)
    if jml < maks_slot:
        sudah_ada = {
            st.session_state.get(f"komp_daerah_{i}")
            for i in range(jml)
        }
        kandidat = next(
            (d for d in daftar_prioritas if d not in sudah_ada),
            daftar_prioritas[0]
        )
        st.session_state[f"komp_daerah_{jml}"] = kandidat
        st.session_state["komp_jumlah_daerah"] = jml + 1


def _kurangi_slot_daerah():
    jml = st.session_state.get("komp_jumlah_daerah", 2)
    if jml > 2:
        st.session_state.pop(f"komp_daerah_{jml - 1}", None)
        st.session_state["komp_jumlah_daerah"] = jml - 1


def _reset_slot_daerah(daftar_prioritas):
    jml = st.session_state.get("komp_jumlah_daerah", 2)
    for i in range(2, jml):
        st.session_state.pop(f"komp_daerah_{i}", None)
    st.session_state["komp_jumlah_daerah"] = 2
    st.session_state["komp_daerah_0"] = daftar_prioritas[0]
    st.session_state["komp_daerah_1"] = daftar_prioritas[1]


@st.dialog("⚖️ Analisis Komparasi Daerah", width="large")
def dialog_komparasi():
    semua_daerah = sorted(df["Nama_Daerah"].unique().tolist())
    urut_populer = (
        df.groupby("Nama_Daerah")["Total pengunjung"]
        .sum()
        .sort_values(ascending=False)
        .index
        .tolist()
    )
    daftar_prioritas = urut_populer + [
        d for d in semua_daerah if d not in urut_populer
    ]

    if "komp_jumlah_daerah" not in st.session_state:
        st.session_state["komp_jumlah_daerah"] = 2
    if "komp_daerah_0" not in st.session_state:
        st.session_state["komp_daerah_0"] = daftar_prioritas[0]
    if "komp_daerah_1" not in st.session_state:
        st.session_state["komp_daerah_1"] = daftar_prioritas[1]

    jumlah_slot = st.session_state["komp_jumlah_daerah"]
    maks_slot = 6

    # --- PANEL PENGATURAN KOTA & 1 TAHUN ---
    with st.container(border=True):
        st.markdown("**📍 Pilih Kota / Kabupaten yang Dibandingkan**")

        for baris in range(0, jumlah_slot, 2):
            cols_slot = st.columns(2)
            for offset in range(2):
                idx = baris + offset
                if idx < jumlah_slot:
                    pilihan_lain = {
                        st.session_state.get(f"komp_daerah_{j}")
                        for j in range(jumlah_slot)
                        if j != idx
                    }
                    opsi_slot = [
                        d for d in semua_daerah if d not in pilihan_lain
                    ]
                    nilai_saat_ini = st.session_state.get(f"komp_daerah_{idx}")
                    if nilai_saat_ini not in opsi_slot:
                        st.session_state[f"komp_daerah_{idx}"] = opsi_slot[0]

                    with cols_slot[offset]:
                        st.selectbox(
                            f"Kota / Kabupaten {idx + 1}",
                            options=opsi_slot,
                            key=f"komp_daerah_{idx}"
                        )

        if jumlah_slot == 2:
            col_btn1, _ = st.columns([1, 2])
            with col_btn1:
                st.button(
                    "➕ Tambah Kota",
                    on_click=_tambah_slot_daerah,
                    args=(daftar_prioritas, maks_slot),
                    key="btn_komp_tambah",
                    use_container_width=True
                )
        else:
            col_b1, col_b2, col_b3 = st.columns([1, 1, 1])
            with col_b1:
                st.button(
                    "➕ Tambah Kota",
                    on_click=_tambah_slot_daerah,
                    args=(daftar_prioritas, maks_slot),
                    disabled=(jumlah_slot >= maks_slot),
                    key="btn_komp_tambah",
                    use_container_width=True
                )
            with col_b2:
                st.button(
                    "➖ Kurangi 1",
                    on_click=_kurangi_slot_daerah,
                    key="btn_komp_kurangi",
                    use_container_width=True
                )
            with col_b3:
                st.button(
                    "🔄 Reset (2)",
                    on_click=_reset_slot_daerah,
                    args=(daftar_prioritas,),
                    key="btn_komp_reset",
                    use_container_width=True
                )

        col_th, _ = st.columns([1, 1])
        with col_th:
            tahun_pilihan = st.selectbox(
                "🗓️ Pilih Tahun:",
                options=tahun_urut,
                index=len(tahun_urut) - 1,
                key="dlg_komp_tahun_tunggal"
            )

    daerah_pilihan = [
        st.session_state[f"komp_daerah_{i}"]
        for i in range(jumlah_slot)
    ]
    urutan_map = {d: i for i, d in enumerate(daerah_pilihan)}
    kolom_k = "Total pengunjung"

    # Data khusus 1 tahun terpilih
    df_tahun_pilihan = df[
        (df["Nama_Daerah"].isin(daerah_pilihan))
        & (df["Tahun"] == tahun_pilihan)
    ].copy()
    df_tahun_pilihan["Urutan"] = df_tahun_pilihan["Nama_Daerah"].map(urutan_map)
    df_tahun_pilihan = df_tahun_pilihan.sort_values("Urutan")

    # Data seluruh tahun untuk perbandingan tren antar kota
    df_tren_kota = df[df["Nama_Daerah"].isin(daerah_pilihan)].copy()
    df_tren_kota["Urutan"] = df_tren_kota["Nama_Daerah"].map(urutan_map)
    df_tren_kota = df_tren_kota.sort_values(["Tahun", "Urutan"])
    df_tren_kota["Tahun_str"] = df_tren_kota["Tahun"].astype(str)

    palet_daerah = [
        "#173D32", "#D6A441", "#327C59",
        "#2E6F95", "#C85A32", "#6A4C93"
    ]

    # --- VISUALISASI 1: PERBANDINGAN PENGUNJUNG PADA TAHUN TERPILIH ---
    maks_y_tahun = df_tahun_pilihan[kolom_k].max()
    fig_bar_komp = px.bar(
        df_tahun_pilihan,
        x="Nama_Daerah",
        y=kolom_k,
        color="Nama_Daerah",
        text=kolom_k,
        color_discrete_sequence=palet_daerah,
        title=f"📊 Perbandingan Total Pengunjung Tahun {tahun_pilihan}",
        labels={
            "Nama_Daerah": "Kota / Kabupaten",
            kolom_k: "Total Pengunjung"
        },
        hover_data={
            "Wisatawan nusantara": ":,.0f",
            "Wisatawan mancanegara": ":,.0f",
            "Tingkat penghunian kamar": ":.2f"
        }
    )
    fig_bar_komp.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside"
    )
    fig_bar_komp.update_layout(
        height=350,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.7)",
        font=dict(color="#173D32"),
        xaxis=dict(gridcolor="rgba(0,0,0,0)"),
        yaxis=dict(
            range=[0, maks_y_tahun * 1.22 if maks_y_tahun > 0 else 10],
            gridcolor="#D5E2D3"
        )
    )

    with st.container(border=True):
        st.plotly_chart(fig_bar_komp, use_container_width=True)

    # --- VISUALISASI 2: PERBANDINGAN TREN ANTAR KOTA ---
    maks_y_tren = df_tren_kota[kolom_k].max()
    fig_tren_komp = px.line(
        df_tren_kota,
        x="Tahun_str",
        y=kolom_k,
        color="Nama_Daerah",
        markers=True,
        text=kolom_k if len(daerah_pilihan) <= 3 else None,
        color_discrete_sequence=palet_daerah,
        title=f"📈 Perbandingan Tren Pengunjung ({min(tahun_urut)}–{max(tahun_urut)})",
        labels={
            "Tahun_str": "Tahun",
            kolom_k: "Total Pengunjung",
            "Nama_Daerah": "Kota / Kabupaten"
        },
        hover_data={
            "Wisatawan nusantara": ":,.0f",
            "Wisatawan mancanegara": ":,.0f",
            "Tingkat penghunian kamar": ":.2f"
        }
    )
    if len(daerah_pilihan) <= 3:
        fig_tren_komp.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="top center"
        )
    fig_tren_komp.update_traces(
        line=dict(width=3.2),
        marker=dict(size=9)
    )
    fig_tren_komp.update_layout(
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.7)",
        font=dict(color="#173D32"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, title=None),
        xaxis=dict(gridcolor="rgba(0,0,0,0)"),
        yaxis=dict(
            range=[0, maks_y_tren * 1.22 if maks_y_tren > 0 else 10],
            gridcolor="#D5E2D3"
        )
    )

    with st.container(border=True):
        st.plotly_chart(fig_tren_komp, use_container_width=True)

    # Ringkasan singkat perbandingan pada tahun terpilih
    urut_akhir = df_tahun_pilihan.sort_values(kolom_k, ascending=False).reset_index(drop=True)
    if len(urut_akhir) >= 2:
        d1, v1_end = urut_akhir.loc[0, "Nama_Daerah"], urut_akhir.loc[0, kolom_k]
        d2, v2_end = urut_akhir.loc[1, "Nama_Daerah"], urut_akhir.loc[1, kolom_k]
        selisih = abs(v1_end - v2_end)
        st.markdown(
            f"""
            <div class="insight-box">
                💡 <strong>Ringkasan Tahun {tahun_pilihan}:</strong> <strong>{d1}</strong>
                (<strong>{v1_end:,.0f}</strong> pengunjung) unggul atas <strong>{d2}</strong>
                (<strong>{v2_end:,.0f}</strong> pengunjung) dengan selisih
                <strong>{selisih:,.0f}</strong> pengunjung.
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================
# 6. BERANDA: HERO RINGKAS
# =====================================

st.markdown('<div id="beranda" class="nav-target"></div>', unsafe_allow_html=True)

st.html(f"""
<div class="hero-jelajah">
    <div class="hero-top-row">
        <span class="hero-badge">📊 BPS PROVINSI JAWA TENGAH</span>
        <div class="hero-meta-chips">
            <span class="meta-chip">🗺️ {df['Nama_Daerah'].nunique()} Kab/Kota</span>
            <span class="meta-chip">🗓️ {min(tahun_urut)}–{max(tahun_urut)}</span>
            <span class="meta-chip">📦 {len(df):,} Data</span>
        </div>
    </div>
    <h1>🌿 JELAJAH JATENG</h1>
    <p>
        Ringkasan indikator utama, peta persebaran, serta peringkat pariwisata 35 kabupaten/kota
        di Jawa Tengah. Gunakan filter periode di bawah untuk memperbarui tampilan data.
    </p>
</div>
""")


# =====================================
# 7. FILTER PERIODE & KARTU KPI
# =====================================

st.markdown('<div id="ringkasan" class="nav-target"></div>', unsafe_allow_html=True)

pilihan_tahun = ["Semua"] + tahun_urut

with st.container(border=True):
    st.markdown("""
    <div class="filter-info-box">
        <div class="filter-info-title">📅 Filter Periode Tampilan</div>
        <div class="filter-info-sub">Pilih tahun untuk memperbarui ringkasan KPI, peta, dan peringkat wilayah.</div>
    </div>
    """, unsafe_allow_html=True)

    tahun = st.radio(
        "Pilih Periode Tahun:",
        options=pilihan_tahun,
        horizontal=True,
        label_visibility="collapsed",
        key="filter_tahun_pill"
    )

if tahun == "Semua":
    data_peta = df.groupby(
        ["Kabupaten/kota", "Nama_Daerah", "kode_wilayah"]
    ).agg({
        "Wisatawan nusantara": "sum",
        "Wisatawan mancanegara": "sum",
        "Total pengunjung": "sum",
        "Jumlah akomodasi": "mean",
        "Jumlah kamar": "mean",
        "Jumlah tempat tidur": "mean",
        "Tingkat penghunian kamar": "mean"
    }).reset_index()

    label_tahun = f"{min(tahun_urut)}–{max(tahun_urut)}"
else:
    data_peta = df[df["Tahun"] == tahun].copy()
    label_tahun = str(int(tahun))


def buat_sub_kpi(kolom, label_default):
    if tahun == "Semua" or tahun not in tahun_urut:
        return label_default, ""
    idx = tahun_urut.index(tahun)
    if idx == 0:
        return f"Tahun awal ({int(tahun)})", ""
    tahun_sebelumnya = tahun_urut[idx - 1]
    nilai_sekarang = df[df["Tahun"] == tahun][kolom].sum()
    nilai_lalu = df[df["Tahun"] == tahun_sebelumnya][kolom].sum()
    if nilai_lalu == 0:
        return f"Data {int(tahun)}", ""
    persen = ((nilai_sekarang - nilai_lalu) / nilai_lalu) * 100
    if persen > 0:
        return f"▲ +{persen:.1f}% vs {int(tahun_sebelumnya)}", "up"
    elif persen < 0:
        return f"▼ {persen:.1f}% vs {int(tahun_sebelumnya)}", "down"
    return f"0.0% vs {int(tahun_sebelumnya)}", ""


total_pengunjung = data_peta["Total pengunjung"].sum()
total_wisnus = data_peta["Wisatawan nusantara"].sum()
total_wisman = data_peta["Wisatawan mancanegara"].sum()
total_akomodasi = data_peta["Jumlah akomodasi"].sum()

sub_total, cls_total = buat_sub_kpi("Total pengunjung", f"Akumulasi {label_tahun}")
sub_wisnus, cls_wisnus = buat_sub_kpi("Wisatawan nusantara", f"Akumulasi {label_tahun}")
sub_wisman, cls_wisman = buat_sub_kpi("Wisatawan mancanegara", f"Akumulasi {label_tahun}")
sub_akomodasi, cls_akomodasi = buat_sub_kpi("Jumlah akomodasi", "Rata-rata tahunan")

st.markdown(f"""
<div class="kpi-grid">
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-title">Total Pengunjung ({label_tahun})</span>
            <span class="kpi-icon-badge">👥</span>
        </div>
        <div class="kpi-value">{total_pengunjung:,.0f}</div>
        <div class="kpi-sub {cls_total}">{sub_total}</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-title">Wisatawan Nusantara</span>
            <span class="kpi-icon-badge">🇮🇩</span>
        </div>
        <div class="kpi-value">{total_wisnus:,.0f}</div>
        <div class="kpi-sub {cls_wisnus}">{sub_wisnus}</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-title">Wisatawan Mancanegara</span>
            <span class="kpi-icon-badge">✈️</span>
        </div>
        <div class="kpi-value">{total_wisman:,.0f}</div>
        <div class="kpi-sub {cls_wisman}">{sub_wisman}</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-title">Jumlah Akomodasi</span>
            <span class="kpi-icon-badge">🏨</span>
        </div>
        <div class="kpi-value">{total_akomodasi:,.0f}</div>
        <div class="kpi-sub {cls_akomodasi}">{sub_akomodasi}</div>
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================
# 8. PETA PERSEBARAN & TOP 5 WILAYAH
# =====================================

st.markdown('<div id="peta-wisata" class="nav-target"></div>', unsafe_allow_html=True)

col_peta, col_top5 = st.columns([1.6, 1])

with col_peta:
    with st.container(border=True):
        st.markdown(f"**🗺️ Peta Persebaran Wisatawan ({label_tahun})**")
        fig_peta = px.choropleth_map(
            data_peta,
            geojson=gdf.__geo_interface__,
            locations="kode_wilayah",
            featureidkey="properties.code",
            color="Total pengunjung",
            color_continuous_scale=["#D8EAD2", "#529975", "#173D32"],
            map_style="carto-positron",
            zoom=6.2,
            center={"lat": -7.15, "lon": 110.14},
            opacity=0.82,
            hover_name="Nama_Daerah",
            hover_data={
                "Total pengunjung": ":,.0f",
                "Wisatawan nusantara": ":,.0f",
                "Wisatawan mancanegara": ":,.0f",
                "Jumlah akomodasi": ":,.0f",
                "Tingkat penghunian kamar": ":.2f",
                "kode_wilayah": False
            },
            labels={
                "Total pengunjung": "Total Pengunjung",
                "Wisatawan nusantara": "Wisnus",
                "Wisatawan mancanegara": "Wisman",
                "Jumlah akomodasi": "Akomodasi",
                "Tingkat penghunian kamar": "TPK (%)"
            }
        )

        fig_peta.update_layout(
            margin={"r": 0, "t": 6, "l": 0, "b": 0},
            height=410,
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#173D32"),
            coloraxis_colorbar_title="Pengunjung"
        )

        st.plotly_chart(fig_peta, use_container_width=True)

with col_top5:
    with st.container(border=True):
        st.markdown(f"**🏆 Top 5 Kunjungan ({label_tahun})**")
        st.caption("Wilayah dengan pengunjung terbanyak & rata-rata TPK.")

        top5_df = (
            data_peta.nlargest(5, "Total pengunjung")
            [["Nama_Daerah", "Total pengunjung", "Tingkat penghunian kamar"]]
            .copy()
        )

        st.dataframe(
            top5_df,
            use_container_width=True,
            hide_index=True,
            height=298,
            column_config={
                "Nama_Daerah": st.column_config.TextColumn("Wilayah"),
                "Total pengunjung": st.column_config.NumberColumn("Pengunjung", format="%d"),
                "Tingkat penghunian kamar": st.column_config.ProgressColumn(
                    "TPK (%)", format="%.1f%%", min_value=0, max_value=100
                )
            }
        )

        wilayah_tertinggi = data_peta.loc[data_peta["Total pengunjung"].idxmax()]
        wilayah_terendah = data_peta.loc[data_peta["Total pengunjung"].idxmin()]

        st.markdown(
            f"""
            <div class="insight-box">
                <strong>Tertinggi:</strong> {wilayah_tertinggi['Nama_Daerah']} ({wilayah_tertinggi['Total pengunjung']:,.0f})<br>
                <strong>Terendah:</strong> {wilayah_terendah['Nama_Daerah']} ({wilayah_terendah['Total pengunjung']:,.0f})
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================
# 9. PERINGKAT & SEBARAN WILAYAH
# =====================================

st.markdown('<div id="peringkat-sebaran" class="nav-target"></div>', unsafe_allow_html=True)
st.write("")

with st.container(border=True):
    st.markdown(f"""
    <div class="hub-header">
        <div class="hub-title">📊 Peringkat & Sebaran Wilayah ({label_tahun})</div>
        <div class="hub-desc">Bandingkan peringkat kabupaten/kota berdasarkan indikator tertentu serta lihat keterkaitan fasilitas akomodasi dengan kunjungan.</div>
    </div>
    """, unsafe_allow_html=True)

    tab_peringkat, tab_hubungan = st.tabs([
        "📊 Peringkat Kabupaten/Kota",
        "🔗 Sebaran Akomodasi & Pengunjung"
    ])

    with tab_peringkat:
        col_var, col_slider = st.columns([1.2, 1])
        with col_var:
            pilihan = st.selectbox(
                "Pilih indikator perbandingan:",
                list(pilihan_variabel.keys()),
                key="main_pilihan_peringkat"
            )
        with col_slider:
            jumlah_wilayah = st.slider(
                "Jumlah Daerah Ditampilkan:",
                min_value=5,
                max_value=35,
                value=10,
                step=5,
                key="main_slider_wilayah"
            )

        kolom_pilihan = pilihan_variabel[pilihan]
        data_vis = (
            data_peta.nlargest(jumlah_wilayah, kolom_pilihan)
            .sort_values(kolom_pilihan, ascending=True)
        )

        fig_bar = px.bar(
            data_vis,
            x=kolom_pilihan,
            y="Nama_Daerah",
            orientation="h",
            color=kolom_pilihan,
            color_continuous_scale=["#9CC9A7", "#327C59", "#173D32"],
            text=kolom_pilihan,
            title=f"Top {jumlah_wilayah} Daerah — {pilihan} ({label_tahun})",
            labels={kolom_pilihan: pilihan, "Nama_Daerah": "Daerah"}
        )

        is_tpk = "TPK" in pilihan
        fig_bar.update_traces(
            texttemplate="%{text:,.2f}%" if is_tpk else "%{text:,.0f}",
            textposition="outside"
        )

        maks_bar = data_vis[kolom_pilihan].max()
        fig_bar.update_layout(
            height=max(410, jumlah_wilayah * 31),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.7)",
            font=dict(color="#173D32"),
            xaxis=dict(
                range=[0, maks_bar * 1.18 if maks_bar > 0 else 10],
                gridcolor="#D5E2D3"
            ),
            yaxis={"categoryorder": "total ascending"},
            coloraxis_showscale=False
        )

        st.plotly_chart(fig_bar, use_container_width=True)

        teratas = data_vis.iloc[-1]
        terbawah = data_vis.iloc[0]
        rata_prov = data_peta[kolom_pilihan].mean()
        val_top = f"{teratas[kolom_pilihan]:.2f}%" if is_tpk else f"{teratas[kolom_pilihan]:,.0f}"
        val_bot = f"{terbawah[kolom_pilihan]:.2f}%" if is_tpk else f"{terbawah[kolom_pilihan]:,.0f}"
        val_avg = f"{rata_prov:.2f}%" if is_tpk else f"{rata_prov:,.0f}"

        st.markdown(
            f"""
            <div class="insight-box">
                💡 <strong>Insight Peringkat:</strong> <strong>{teratas['Nama_Daerah']}</strong> menempati posisi tertinggi
                dengan nilai <strong>{val_top}</strong>, sedangkan rata-rata Jawa Tengah sebesar <strong>{val_avg}</strong>.
                Di antara {jumlah_wilayah} daerah yang ditampilkan, posisi terendah ditempati <strong>{terbawah['Nama_Daerah']}</strong> (<strong>{val_bot}</strong>).
            </div>
            """,
            unsafe_allow_html=True
        )

    with tab_hubungan:
        fig_scatter = px.scatter(
            data_peta,
            x="Jumlah akomodasi",
            y="Total pengunjung",
            size="Jumlah kamar",
            color="Tingkat penghunian kamar",
            color_continuous_scale=["#D6A441", "#327C59", "#173D32"],
            hover_name="Nama_Daerah",
            hover_data={
                "Jumlah akomodasi": ":,.0f",
                "Total pengunjung": ":,.0f",
                "Jumlah kamar": ":,.0f",
                "Tingkat penghunian kamar": ":.2f"
            },
            title=f"Sebaran Jumlah Akomodasi vs Total Pengunjung ({label_tahun})",
            labels={
                "Jumlah akomodasi": "Jumlah Akomodasi",
                "Total pengunjung": "Total Pengunjung",
                "Tingkat penghunian kamar": "TPK (%)"
            }
        )
        fig_scatter.update_layout(
            height=440,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.7)",
            font=dict(color="#173D32"),
            xaxis=dict(gridcolor="#D5E2D3"),
            yaxis=dict(gridcolor="#D5E2D3")
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
        st.caption("Ukuran lingkaran menunjukkan jumlah kamar yang tersedia, sedangkan warna menunjukkan persentase Tingkat Penghunian Kamar (TPK).")


# =====================================
# 10. HUB SIMETRIS: EKSPLORASI & ANALISIS
# =====================================

st.markdown('<div id="hub-fitur" class="nav-target"></div>', unsafe_allow_html=True)
st.write("")

col_hub_eks, col_hub_ana = st.columns(2)

# --- PANEL KIRI: MENU EKSPLORASI DATA ---
with col_hub_eks:
    with st.container(border=True):
        st.markdown("""
        <div class="hub-header">
            <div class="hub-title">🧭 Menu Eksplorasi Data</div>
            <div class="hub-desc">Lihat tabel lengkap per tahun/wilayah, ekspor Excel, atau cek kualitas dataset.</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "📋 **Tabel Data & Unduh Excel**\n\nFilter per tahun atau daerah lalu ekspor .xlsx",
            key="btn_eksplorasi_tabel",
            use_container_width=True
        ):
            dialog_tabel_data()

        if st.button(
            "🔍 **Audit Kualitas Dataset**\n\nRingkasan validasi & pembersihan data BPS",
            key="btn_eksplorasi_kualitas",
            use_container_width=True
        ):
            dialog_kualitas_data()

# --- PANEL KANAN: FITUR ANALISIS PARIWISATA ---
with col_hub_ana:
    with st.container(border=True):
        st.markdown("""
        <div class="hub-header">
            <div class="hub-title">📈 Fitur Analisis Pariwisata</div>
            <div class="hub-desc">Evaluasi tren pertumbuhan tahunan serta komparasi antardaerah.</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "📈 **Analisis Tren 2021–2025**\n\nDinamika kenaikan & penurunan wisatawan Jawa Tengah",
            key="btn_analisis_tren",
            use_container_width=True
        ):
            dialog_perkembangan()

        if st.button(
            "⚖️ **Analisis Komparasi Daerah**\n\nBandingkan tren & kunjungan antar kota/kabupaten",
            key="btn_analisis_komparasi",
            use_container_width=True
        ):
            dialog_komparasi()


# =====================================
# 11. FOOTER & SUMBER DATA
# =====================================

st.markdown('<div id="sumber" class="nav-target"></div>', unsafe_allow_html=True)

st.html("""
<div class="footer-jelajah">
    <h4>📚 Sumber Data dan Keterangan</h4>
    <p>
        Data pariwisata kabupaten/kota di Provinsi Jawa Tengah (2021–2025) bersumber dari
        Badan Pusat Statistik (BPS) dan batas administrasi GeoJSON dari PetaNusa:<br>
        • <a href="https://jateng.bps.go.id/id/statistics-table/2/MjE4NSMy/banyaknya-pengunjung-daya-tarik-wisata-dan-event-menurut-kabupaten-kota-di-jawa-tengah.html" target="_blank">BPS Jateng — Pengunjung Daya Tarik Wisata & Event</a> &nbsp;|&nbsp;
        <a href="https://jateng.bps.go.id/id/statistics-table/2/MTk3MiMy/-tingkat-penghunian-kamar--tpk--pada-hotel-bintang-dan-non-bintang-menurut-kabupaten-kota-dan-kelas-hotel--provinsi-jawa-tengah--unit-.html" target="_blank">BPS Jateng — TPK Hotel</a> &nbsp;|&nbsp;
        <a href="https://jateng.bps.go.id/id/statistics-table/3/ZEdWTmFXVlpWMDFCUms5MFJuTTNabEIyVVZOSlVUMDkjMyMzMzAw/jumlah-akomodasi--kamar--dan-tempat-tidur-yang-tersedia-pada-hotel-nonbintang-dan-akomodasi-lainnya--menurut-kabupaten-kota-di-provinsi-jawa-tengah.html?year=2025" target="_blank">BPS Jateng — Akomodasi, Kamar & Tempat Tidur</a> &nbsp;|&nbsp;
        <a href="https://www.petanusa.web.id/" target="_blank">GeoJSON PetaNusa</a>
    </p>
    <div class="footer-copy">
        🌿 JELAJAH JATENG • Dashboard Pariwisata Provinsi Jawa Tengah
    </div>
</div>
""")