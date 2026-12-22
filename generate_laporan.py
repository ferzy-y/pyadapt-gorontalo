"""
Generator Laporan Proyek Akhir Format Microsoft Word (.docx)
Proyek Akhir: Prototipe Sistem Pembelajaran Adaptif Berbasis Kecerdasan Buatan (PyAdapt Gorontalo)
Mata Kuliah: Kecerdasan Buatan dan Pembelajaran Adaptif (EAF604053)
Program Studi S1 Pendidikan Teknologi Informasi — Universitas Negeri Gorontalo
"""

import json
import os
import pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVAL_PATH = os.path.join(BASE_DIR, "models", "evaluasi_model.json")
DATASET_PATH = os.path.join(BASE_DIR, "dataset_siswa.csv")
DOCS_DIR = os.path.join(BASE_DIR, "docs")
OUTPUT_DOCX = os.path.join(DOCS_DIR, "Laporan_Proyek_Akhir_PyAdapt_Gorontalo.docx")

FLOWCHART_PNG = os.path.join(DOCS_DIR, "flowchart_pyadapt.png")
USABILITY_CSV = os.path.join(DOCS_DIR, "hasil_usability_12_responden.csv")
GOOGLE_FORM_URL = "https://docs.google.com/forms/d/1VOaYU4-qRZ4jK9CiQdzytdmbxpKSbzuXR2phdXyvA8Y/edit"


def kategori_likert(pct: float) -> str:
    if pct >= 81.0:
        return "Sangat Layak"
    if pct >= 61.0:
        return "Layak"
    if pct >= 41.0:
        return "Cukup Layak"
    if pct >= 21.0:
        return "Kurang Layak"
    return "Tidak Layak"


def set_cell_shading(cell, fill_hex: str):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_page_number(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_body_p(doc: Document, text: str, bold_prefix: str = None, space_after: int = 6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.first_line_indent = Cm(1.0)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    return p


def add_bullet(doc: Document, text: str, bold_prefix: str = None):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    return p


def add_chapter_title(doc: Document, bab: str, title: str):
    doc.add_page_break()
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(2)
    r1 = p1.add_run(bab)
    r1.bold = True
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(14)
    r1.font.color.rgb = RGBColor(0x0F, 0x25, 0x44)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(14)
    r2 = p2.add_run(title)
    r2.bold = True
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(14)
    r2.font.color.rgb = RGBColor(0x0F, 0x25, 0x44)


def add_section_heading(doc: Document, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0x0F, 0x25, 0x44)
    return p


def add_styled_table(doc: Document, headers: list[str], rows: list[list[str]], caption: str = None, col_widths: list[float] = None):
    if caption:
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_before = Pt(8)
        pc.paragraph_format.space_after = Pt(4)
        pc.paragraph_format.keep_with_next = True
        rc = pc.add_run(caption)
        rc.bold = True
        rc.font.name = "Times New Roman"
        rc.font.size = Pt(11)

    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    hdr_cells = table.rows[0].cells
    for idx, h in enumerate(headers):
        set_cell_shading(hdr_cells[idx], "0F2544")
        set_cell_margins(hdr_cells[idx], top=90, bottom=90, left=100, right=100)
        hdr_cells[idx].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = hdr_cells[idx].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            set_cell_shading(row_cells[c_idx], bg)
            set_cell_margins(row_cells[c_idx], top=70, bottom=70, left=100, right=100)
            row_cells[c_idx].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = row_cells[c_idx].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(str(val))
            r.font.name = "Times New Roman"
            r.font.size = Pt(10.5)

    if col_widths:
        for row in table.rows:
            for idx, w in enumerate(col_widths):
                row.cells[idx].width = Cm(w)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)
    return table


def add_code_box(doc: Document, code_text: str, caption: str = None):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(6)
        pc.paragraph_format.space_after = Pt(3)
        pc.paragraph_format.keep_with_next = True
        rc = pc.add_run(caption)
        rc.bold = True
        rc.font.name = "Times New Roman"
        rc.font.size = Pt(10.5)

    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F1F5F9")
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.1
    r = p.add_run(code_text)
    r.font.name = "Consolas"
    r.font.size = Pt(9.5)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_screenshot_box(doc: Document, label: str, instruction: str):
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, "EFF6FF")
    set_cell_margins(cell, top=220, bottom=220, left=180, right=180)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run(f"[ SISIPKAN GAMBAR: {label} ]\n")
    r1.bold = True
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
    r2 = p.add_run(instruction)
    r2.italic = True
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10)
    r2.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_before = Pt(3)
    pc.paragraph_format.space_after = Pt(8)
    rc = pc.add_run(label)
    rc.italic = True
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(10.5)


def build_report():
    with open(EVAL_PATH, "r", encoding="utf-8") as f:
        eval_data = json.load(f)
    df_sample = pd.read_csv(DATASET_PATH).head(10)
    df_usab = pd.read_csv(USABILITY_CSV)
    n_resp = len(df_usab)
    likert_cols = list(df_usab.columns[5:15])
    pred_counts = df_usab.iloc[:, 4].value_counts().to_dict()
    p_labels = [
        ("P1", "Alur penggunaan aplikasi mudah dipahami tanpa panduan rumit"),
        ("P2", "Menu navigasi dan tombol mudah ditemukan serta berfungsi baik"),
        ("P3", "Fitur Daftar Bab & Sub-Bab memudahkan perpindahan materi"),
        ("P4", "Tata letak, warna, dan ukuran huruf nyaman dilihat"),
        ("P5", "Tampilan potongan kode Python dan output mudah dibaca"),
        ("P6", "Materi Percabangan & Perulangan dan studi kasus Gorontalo jelas"),
        ("P7", "Fitur timer dan tombol Petunjuk (Hint) membantu pengerjaan kuis"),
        ("P8", "Tampilan hasil prediksi AI, probabilitas, dan pembahasan mudah dipahami"),
        ("P9", "Rekomendasi adaptif & pembatasan ulang kuis kelas Tinggi terasa sesuai"),
        ("P10", "Kepuasan keseluruhan dan kelayakan sebagai media belajar pemrograman"),
    ]
    usability_rows = []
    grand_total = 0
    max_per_item = n_resp * 5
    for (kode, deskripsi), col in zip(p_labels, likert_cols):
        skor = int(df_usab[col].sum())
        grand_total += skor
        pct = (skor / max_per_item) * 100.0
        usability_rows.append([kode, deskripsi, f"{skor} / {max_per_item}", f"{pct:.2f}% ({kategori_likert(pct)})"])
    grand_max = n_resp * 10 * 5
    grand_pct = (grand_total / grand_max) * 100.0
    grand_cat = kategori_likert(grand_pct)
    usability_rows.append([
        "Total / Rata-rata",
        f"Skor Kelayakan Keseluruhan (N = {n_resp} Responden)",
        f"{grand_total} / {grand_max}",
        f"{grand_pct:.2f}% ({grand_cat})",
    ])

    doc = Document()

    # Pengaturan halaman A4 & margin standar akademik (4-3-3-3 cm)
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3.0)
        section.bottom_margin = Cm(3.0)
        section.left_margin = Cm(4.0)
        section.right_margin = Cm(3.0)
        section.different_first_page_header_footer = True
        add_page_number(section)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(12)

    # =========================================================================
    # HALAMAN SAMPUL (COVER)
    # =========================================================================
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("LAPORAN PROYEK AKHIR\n")
    r.bold = True
    r.font.size = Pt(16)
    r.font.color.rgb = RGBColor(0x0F, 0x25, 0x44)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run(
        "PROTOTIPE SISTEM PEMBELAJARAN ADAPTIF BERBASIS KECERDASAN BUATAN\n"
        "MATERI DASAR PEMROGRAMAN PYTHON (PYADAPT GORONTALO)\n"
        "PADA SATUAN PENDIDIKAN SMK/SMA DI PROVINSI GORONTALO"
    )
    r_sub.bold = True
    r_sub.font.size = Pt(13.5)

    p_mk = doc.add_paragraph()
    p_mk.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_mk.paragraph_format.space_after = Pt(24)
    r_mk = p_mk.add_run(
        "Diajukan untuk Memenuhi Tugas Proyek Akhir (Ujian Akhir Semester)\n"
        "Mata Kuliah: Kecerdasan Buatan dan Pembelajaran Adaptif (EAF604053)"
    )
    r_mk.font.size = Pt(11.5)

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_after = Pt(24)
    r_logo = p_logo.add_run("[ SISIPKAN LOGO UNIVERSITAS NEGERI GORONTALO ]")
    r_logo.italic = True
    r_logo.font.size = Pt(11)
    r_logo.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    p_dsn = doc.add_paragraph()
    p_dsn.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dsn.paragraph_format.space_after = Pt(20)
    r_dsn1 = p_dsn.add_run("Dosen Pengampu:\n")
    r_dsn1.bold = True
    r_dsn1.font.size = Pt(11.5)
    r_dsn2 = p_dsn.add_run(
        "Dr. Manda Rohandi, S.Kom., M.Kom. | Ihsanulfu'ad Suwandi, S.Pd., M.Pd.\n"
        "Sri Ayu Ashari, S.Pd., M.Pd. | Hermila A., S.Si., M.Pd. | Haeriani H., S.Pd., M.Pd."
    )
    r_dsn2.font.size = Pt(10.5)

    p_grp = doc.add_paragraph()
    p_grp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_grp.paragraph_format.space_after = Pt(32)
    r_g1 = p_grp.add_run("Disusun Oleh — Kelompok [Nomor Kelompok]:\n")
    r_g1.bold = True
    r_g1.font.size = Pt(11.5)
    r_g2 = p_grp.add_run(
        "1. [Nama Anggota 1] — [NIM]\n"
        "2. [Nama Anggota 2] — [NIM]\n"
        "3. [Nama Anggota 3] — [NIM]\n"
        "4. [Nama Anggota 4] — [NIM]"
    )
    r_g2.font.size = Pt(11.5)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run(
        "PROGRAM STUDI S1 PENDIDIKAN TEKNOLOGI INFORMASI\n"
        "JURUSAN TEKNIK INFORMATIKA — FAKULTAS TEKNIK\n"
        "UNIVERSITAS NEGERI GORONTALO\n"
        "2026"
    )
    r_inst.bold = True
    r_inst.font.size = Pt(12.5)
    r_inst.font.color.rgb = RGBColor(0x0F, 0x25, 0x44)

    # =========================================================================
    # KATA PENGANTAR & DAFTAR ISI
    # =========================================================================
    add_chapter_title(doc, "KATA PENGANTAR", "")
    add_body_p(
        doc,
        "Puji syukur ke hadirat Tuhan Yang Maha Esa atas rahmat dan karunia-Nya sehingga penulis dapat menyelesaikan "
        "Proyek Akhir serta menyusun laporan berjudul 'Prototipe Sistem Pembelajaran Adaptif Berbasis Kecerdasan Buatan "
        "Materi Dasar Pemrograman Python (PyAdapt Gorontalo) pada Satuan Pendidikan SMK/SMA di Provinsi Gorontalo'. "
        "Laporan ini disusun untuk memenuhi persyaratan Ujian Akhir Semester pada mata kuliah Kecerdasan Buatan dan "
        "Pembelajaran Adaptif (EAF604053) di Program Studi S1 Pendidikan Teknologi Informasi, Universitas Negeri Gorontalo.",
    )
    add_body_p(
        doc,
        "Prototipe yang dikembangkan mengintegrasikan model klasifikasi Machine Learning (Random Forest Classifier) "
        "dari Tugas 4 ke dalam aplikasi web berbasis Python Flask untuk menyesuaikan penyajian materi dan latihan "
        "pemrograman sesuai tingkat kemampuan peserta didik (Rendah, Sedang, dan Tinggi). Penulis mengucapkan terima "
        "kasih kepada seluruh dosen pengampu, rekan kelompok, serta para responden uji usability yang telah berpartisipasi "
        "memberikan masukan berharga bagi penyempurnaan prototipe ini.",
    )
    p_ttd = doc.add_paragraph()
    p_ttd.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ttd.paragraph_format.space_before = Pt(18)
    r_ttd = p_ttd.add_run("Gorontalo, Desember 2026\n\nTim Penyusun")
    r_ttd.font.size = Pt(12)

    add_chapter_title(doc, "DAFTAR ISI", "")
    toc_lines = [
        ("HALAMAN SAMPUL", "i"),
        ("KATA PENGANTAR", "ii"),
        ("DAFTAR ISI", "iii"),
        ("BAB I. PENDAHULUAN", "1"),
        ("   1.1 Latar Belakang", "1"),
        ("   1.2 Rumusan Masalah", "2"),
        ("   1.3 Tujuan Proyek", "2"),
        ("   1.4 Manfaat Proyek", "3"),
        ("BAB II. KAJIAN TEORI", "4"),
        ("   2.1 Kecerdasan Buatan dan Machine Learning", "4"),
        ("   2.2 Sistem Pembelajaran Adaptif", "4"),
        ("   2.3 Model Prediksi dan Metrik Evaluasi", "5"),
        ("   2.4 Teknologi Pengembangan Aplikasi", "6"),
        ("   2.5 Materi Dasar Pemrograman Python", "6"),
        ("BAB III. METODE PENGEMBANGAN", "7"),
        ("   3.1 Analisis Kebutuhan", "7"),
        ("   3.2 Rancangan Arsitektur dan Alur Kerja Sistem", "8"),
        ("   3.3 Rancangan Mekanisme Adaptasi", "8"),
        ("   3.4 Perancangan Dataset dan Integrasi Model AI", "9"),
        ("   3.5 Perancangan Antarmuka Pengguna dan Rencana Pengujian", "10"),
        ("BAB IV. HASIL DAN PEMBAHASAN", "11"),
        ("   4.1 Hasil Pembangunan dan Evaluasi Model AI (Tugas 4)", "11"),
        ("   4.2 Implementasi Antarmuka Aplikasi", "13"),
        ("   4.3 Bukti Integrasi Model AI dan Mekanisme Adaptasi", "15"),
        ("   4.4 Hasil Pengujian Fungsional (Black-Box Testing)", "16"),
        ("   4.5 Hasil Pengujian Usability (Minimal 10 Responden) dan Perbaikan Produk", "17"),
        ("BAB V. PENUTUP", "19"),
        ("   5.1 Kesimpulan", "19"),
        ("   5.2 Saran", "19"),
        ("DAFTAR PUSTAKA", "20"),
        ("LAMPIRAN", "21"),
    ]
    add_styled_table(
        doc,
        ["Bagian / Bab", "Estimasi Hal."],
        [[a, b] for a, b in toc_lines],
        caption="Catatan: Perbarui nomor halaman secara otomatis melalui menu References > Table of Contents di Microsoft Word setelah menyisipkan seluruh gambar.",
        col_widths=[11.5, 2.5],
    )

    # =========================================================================
    # BAB I. PENDAHULUAN
    # =========================================================================
    add_chapter_title(doc, "BAB I", "PENDAHULUAN")

    add_section_heading(doc, "1.1 Latar Belakang")
    add_body_p(
        doc,
        "Pembelajaran Dasar-Dasar Pemrograman, khususnya materi struktur kontrol seperti percabangan (if-elif-else) "
        "dan perulangan (for dan while) pada bahasa Python, merupakan fondasi utama bagi peserta didik SMK jurusan "
        "Pengembangan Perangkat Lunak dan Gim (PPLG) maupun mata pelajaran Informatika tingkat SMA di Provinsi Gorontalo. "
        "Penguasaan logika pemrograman pada tahap awal sangat menentukan keberhasilan siswa dalam mempelajari topik "
        "lanjutan seperti pemrograman berorientasi objek, pengembangan web, dan basis data.",
    )
    add_body_p(
        doc,
        "Namun demikian, praktik pembelajaran di kelas umumnya masih menggunakan pendekatan seragam (one-size-fits-all), "
        "di mana seluruh siswa menerima urutan materi, tingkat kesulitan soal, dan umpan balik yang sama. Padahal, "
        "latar belakang pemahaman logika dan kecepatan belajar tiap siswa sangat beragam. Siswa yang belum memahami "
        "konsep dasar sering kesulitan mengikuti materi lanjutan, sedangkan siswa berkemampuan tinggi berisiko merasa "
        "jenuh karena tidak mendapatkan tantangan yang sesuai.",
    )
    add_body_p(
        doc,
        "Perkembangan Kecerdasan Buatan (Artificial Intelligence) dan Machine Learning membuka peluang besar untuk "
        "membangun Sistem Pembelajaran Adaptif (Adaptive Learning System). Melalui pemodelan klasifikasi terhadap "
        "aktivitas belajar siswa — seperti skor kuis, durasi pengerjaan, frekuensi penggunaan petunjuk (hint), dan "
        "waktu membaca materi — sistem dapat memprediksi tingkat kemampuan siswa secara otomatis. Berdasarkan hasil "
        "prediksi tersebut, aplikasi menyesuaikan materi atau latihan berikutnya agar pengalaman belajar menjadi lebih "
        "personal, efektif, dan relevan dengan konteks satuan pendidikan di Provinsi Gorontalo.",
    )

    add_section_heading(doc, "1.2 Rumusan Masalah")
    add_body_p(doc, "Berdasarkan latar belakang di atas, rumusan masalah dalam proyek akhir ini adalah sebagai berikut:", space_after=4)
    add_bullet(doc, "Bagaimana membangun dan mengevaluasi model prediksi kemampuan siswa berbasis Machine Learning (Tugas 4) serta mengintegrasikannya secara langsung ke dalam aplikasi web Flask?")
    add_bullet(doc, "Bagaimana merancang dan mengimplementasikan mekanisme adaptasi materi dan latihan Dasar Pemrograman Python berdasarkan hasil prediksi kemampuan siswa (Rendah, Sedang, dan Tinggi)?")
    add_bullet(doc, "Bagaimana hasil pengujian fungsional (black-box) dan pengujian usability (minimal 10 responden) terhadap prototipe aplikasi PyAdapt Gorontalo?")

    add_section_heading(doc, "1.3 Tujuan Proyek")
    add_bullet(doc, "Mengintegrasikan model prediksi Random Forest Classifier hasil evaluasi Tugas 4 ke dalam prototipe aplikasi web pembelajaran berbasis Python Flask.")
    add_bullet(doc, "Menghasilkan mekanisme adaptasi nyata yang menyajikan materi remedial terbimbing (kelas Rendah), latihan terarah (kelas Sedang), serta pengayaan lanjutan tanpa perlu mengulang kuis (kelas Tinggi).")
    add_bullet(doc, "Membuktikan kelayakan fungsi dan kemudahan penggunaan aplikasi melalui pengujian fungsional otomatis dan uji usability pada minimal 10 responden.")

    add_section_heading(doc, "1.4 Manfaat Proyek")
    add_bullet(doc, "Membantu peserta didik SMK/SMA di Provinsi Gorontalo belajar pemrograman Python sesuai kebutuhan dan kecepatan masing-masing.", bold_prefix="Bagi Peserta Didik: ")
    add_bullet(doc, "Menyediakan contoh media bantu ajar adaptif yang mampu memetakan kebutuhan remedial maupun pengayaan siswa secara cepat.", bold_prefix="Bagi Pendidik (Guru Informatika/PPLG): ")
    add_bullet(doc, "Mengasah kompetensi pengembangan sistem cerdas berbasis web yang setara dengan capaian KKNI Level 6.", bold_prefix="Bagi Mahasiswa Pengembang: ")

    # =========================================================================
    # BAB II. KAJIAN TEORI
    # =========================================================================
    add_chapter_title(doc, "BAB II", "KAJIAN TEORI")

    add_section_heading(doc, "2.1 Kecerdasan Buatan dan Machine Learning")
    add_body_p(
        doc,
        "Kecerdasan Buatan (Artificial Intelligence/AI) adalah cabang ilmu komputer yang berfokus pada pengembangan "
        "sistem yang mampu melakukan tugas-tugas yang biasanya memerlukan kecerdasan manusia, seperti penalaran, "
        "pengenalan pola, dan pengambilan keputusan. Salah satu subbidang utama AI adalah Machine Learning (ML), yaitu "
        "metode yang memungkinkan komputer belajar dari data historis tanpa diprogram secara eksplisit untuk setiap aturan.",
    )
    add_body_p(
        doc,
        "Dalam konteks pendidikan, pendekatan Supervised Learning bertipe klasifikasi banyak digunakan untuk memetakan "
        "fitur perilaku belajar siswa ke dalam kategori tingkat penguasaan tertentu (misalnya Rendah, Sedang, dan Tinggi). "
        "Model yang telah dilatih pada data berlabel kemudian dapat memprediksi kategori siswa baru secara real-time.",
    )

    add_section_heading(doc, "2.2 Sistem Pembelajaran Adaptif (Adaptive Learning System)")
    add_body_p(
        doc,
        "Sistem Pembelajaran Adaptif adalah sistem pembelajaran berbasis teknologi yang secara dinamis menyesuaikan "
        "urutan materi, cara penyajian, tingkat kesulitan latihan, atau umpan balik sesuai karakteristik dan performa "
        "masing-masing peserta didik. Secara konseptual, sistem pembelajaran adaptif terdiri atas empat komponen utama:",
    )
    add_bullet(doc, "Basis pengetahuan yang merepresentasikan struktur materi pelajaran dan hubungan antar sub-topik (opsional pada proyek ini).", bold_prefix="Domain Model: ")
    add_bullet(doc, "Representasi status penguasaan, riwayat interaksi, atau profil gaya belajar peserta didik (opsional pada proyek ini).", bold_prefix="Student Model: ")
    add_bullet(doc, "Komponen inti (wajib) yang memanfaatkan hasil prediksi model AI untuk menentukan rekomendasi materi, latihan, atau umpan balik.", bold_prefix="Mekanisme Adaptasi: ")
    add_bullet(doc, "Antarmuka aplikasi yang dapat dioperasikan secara langsung oleh pengguna untuk mempelajari materi, mengerjakan kuis, dan menerima rekomendasi (wajib).", bold_prefix="Antarmuka Pengguna (User Interface): ")

    add_section_heading(doc, "2.3 Model Prediksi dan Metrik Evaluasi")
    add_body_p(
        doc,
        "Pada tahap pembangunan model prediksi (Tugas 4), tiga algoritma klasifikasi dibandingkan untuk memperoleh "
        "performa terbaik pada data tabular performa siswa:",
    )
    add_bullet(doc, "Algoritma ensemble learning yang membangun banyak pohon keputusan (decision trees) secara acak lalu menggabungkan prediksinya melalui pemungutan suara mayoritas. Random Forest unggul dalam stabilitas, tahan terhadap overfitting, serta menyediakan informasi bobot kepentingan fitur (feature importance).", bold_prefix="Random Forest Classifier: ")
    add_bullet(doc, "Algoritma klasifikasi berbentuk struktur pohon aturan if-then yang mudah diinterpretasikan, namun pada pohon tunggal lebih rentan terhadap variansi data uji.", bold_prefix="Decision Tree Classifier: ")
    add_bullet(doc, "Algoritma probabilistik berbasis Teorema Bayes dengan asumsi distribusi Gaussian dan independensi antar fitur.", bold_prefix="Gaussian Naive Bayes: ")
    add_body_p(
        doc,
        "Evaluasi performa model klasifikasi dilakukan menggunakan empat metrik utama pada data uji (20% dari total dataset): "
        "Accuracy (proporsi prediksi benar secara keseluruhan), Precision (ketepatan prediksi positif per kelas), "
        "Recall (kemampuan model menangkap seluruh data aktual tiap kelas), dan F1-Score (rata-rata harmonis Precision dan Recall), "
        "serta dilengkapi Confusion Matrix untuk memeriksa pola kesalahan klasifikasi antar kelas.",
    )

    add_section_heading(doc, "2.4 Teknologi Pengembangan Aplikasi")
    add_bullet(doc, "Bahasa pemrograman utama yang digunakan baik untuk pelatihan model AI maupun backend aplikasi web.", bold_prefix="Python 3.12: ")
    add_bullet(doc, "Micro-framework web Python yang ringan, modular, dan mudah diintegrasikan dengan pustaka Machine Learning melalui arsitektur routing dan template Jinja2.", bold_prefix="Flask: ")
    add_bullet(doc, "Pustaka Machine Learning standar industri untuk pelatihan, evaluasi, dan serialisasi model klasifikasi.", bold_prefix="Scikit-Learn, Pandas, NumPy, dan Joblib: ")
    add_bullet(doc, "Digunakan untuk membangun antarmuka responsif mandiri (tanpa ketergantungan CDN internet), pelacak durasi membaca materi, timer kuis otomatis, penghitung hint, dan latihan interaktif.", bold_prefix="HTML5, CSS3, dan JavaScript: ")

    add_section_heading(doc, "2.5 Materi Dasar Pemrograman Python")
    add_body_p(
        doc,
        "Ruang lingkup materi pembelajaran yang diangkat adalah Struktur Kontrol pada Python yang dibagi ke dalam "
        "empat bab utama beserta sepuluh sub-bab terstruktur: (1) Percabangan if, elif, else; (2) Operator Perbandingan "
        "dan Logika; (3) Perulangan for dengan fungsi range() dan iterasi list; serta (4) Perulangan while, kontrol alur "
        "break/continue, dan studi kasus kontekstual transaksi kantin SMK di Provinsi Gorontalo.",
    )

    # =========================================================================
    # BAB III. METODE PENGEMBANGAN
    # =========================================================================
    add_chapter_title(doc, "BAB III", "METODE PENGEMBANGAN")

    add_section_heading(doc, "3.1 Analisis Kebutuhan")
    add_body_p(doc, "Kebutuhan sistem dibagi menjadi kebutuhan fungsional dan non-fungsional sebagai berikut:", space_after=4)
    add_bullet(doc, "Menyediakan 5 halaman wajib (Beranda, Materi dengan daftar sub-bab, Kuis 10 soal + timer + hint, Hasil Belajar & Prediksi AI, serta Rekomendasi Adaptif) ditambah 1 halaman Evaluasi Model Tugas 4.", bold_prefix="Kebutuhan Fungsional: ")
    add_bullet(doc, "Memanggil file model AI (model_adaptif.pkl) secara real-time saat kuis dikirim, menampilkan probabilitas tiap kelas, menyajikan materi rekomendasi sesuai prediksi, serta membatasi agar siswa yang sudah mencapai kelas Tinggi tidak perlu mengulangi kuis.", bold_prefix="Kebutuhan Adaptasi AI: ")
    add_bullet(doc, "Tampilan bersih dan responsif di berbagai ukuran layar, berjalan stabil secara lokal tanpa ketergantungan internet/CDN eksternal, serta waktu respons prediksi di bawah 1 detik.", bold_prefix="Kebutuhan Non-Fungsional: ")

    add_section_heading(doc, "3.2 Rancangan Arsitektur dan Alur Kerja Sistem")
    add_body_p(
        doc,
        "Alur kerja prototipe PyAdapt Gorontalo dirancang dalam enam langkah berurutan yang mencerminkan siklus "
        "pembelajaran adaptif: (1) Siswa membuka Halaman Utama dan mengisi identitas (nama serta asal sekolah di Gorontalo); "
        "(2) Siswa mempelajari Halaman Materi yang dilengkapi navigasi Daftar Bab & Sub-Bab sementara timer mencatat durasi baca; "
        "(3) Siswa mengerjakan 10 soal pilihan ganda pada Halaman Kuis sementara sistem mencatat skor, waktu pengerjaan, dan "
        "jumlah petunjuk (hint) yang dibuka; (4) Backend Flask mengirimkan 4 fitur tersebut ke model Random Forest (Tugas 4); "
        "(5) Halaman Hasil menampilkan skor, probabilitas prediksi AI, dan pembahasan soal; serta (6) Halaman Rekomendasi "
        "menyajikan materi dan latihan interaktif yang disesuaikan dengan hasil prediksi.",
    )
    if os.path.exists(FLOWCHART_PNG):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(4)
        p_img.add_run().add_picture(FLOWCHART_PNG, width=Cm(13.5))
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_after = Pt(8)
        rc = pc.add_run("Gambar 3.1 Diagram Alur Kerja (Flowchart) Sistem PyAdapt Gorontalo")
        rc.italic = True
        rc.font.name = "Times New Roman"
        rc.font.size = Pt(10.5)
    else:
        add_screenshot_box(
            doc,
            "Gambar 3.1 Diagram Alur Kerja (Flowchart) Sistem PyAdapt Gorontalo",
            "Opsional: Sisipkan diagram alur 6 langkah (Beranda -> Materi -> Kuis -> Model Random Forest -> Hasil AI -> Rekomendasi Adaptif).",
        )

    add_section_heading(doc, "3.3 Rancangan Mekanisme Adaptasi")
    add_body_p(
        doc,
        "Mekanisme adaptasi memetakan keluaran kelas dari model Random Forest ke dalam tiga strategi pembelajaran berbeda, "
        "termasuk aturan pembatasan ulang kuis bagi siswa yang telah mencapai ketuntasan pada kelas Tinggi:",
    )
    add_styled_table(
        doc,
        ["Hasil Prediksi AI", "Strategi Adaptasi", "Konten & Latihan yang Disajikan", "Aturan Ulang Kuis"],
        [
            [
                "Rendah",
                "Mode Penguatan Dasar (Remedial Terbimbing)",
                "Penjelasan ulang dengan analogi lampu lalu lintas Kota Gorontalo, bedah fungsi range() langkah demi langkah, serta 2 latihan dasar interaktif.",
                "Diperbolehkan mengulangi kuis untuk memperbaiki pemahaman.",
            ],
            [
                "Sedang",
                "Mode Latihan Terarah & Pendalaman Kasus",
                "Studi kasus UMKM/tarif bentor Gorontalo, tips membedakan break vs continue, serta 2 latihan studi kasus menengah interaktif.",
                "Diperbolehkan mengulangi kuis untuk naik ke kelas Tinggi.",
            ],
            [
                "Tinggi",
                "Mode Pengayaan & Tantangan Lanjutan",
                "Materi lanjutan Nested Loop (rekap nilai 2 kelas SMK Gorontalo), tantangan mini-project Sistem Kasir Kantin, serta 2 latihan lanjutan.",
                "Dibatasi (Tuntas): tombol ulang kuis disembunyikan & akses /kuis dialihkan otomatis.",
            ],
        ],
        caption="Tabel 3.1 Aturan Mekanisme Adaptasi Berdasarkan Hasil Prediksi Model AI",
        col_widths=[2.2, 3.2, 5.4, 3.2],
    )

    add_section_heading(doc, "3.4 Perancangan Dataset dan Integrasi Model AI")
    add_body_p(
        doc,
        "Dataset simulasi realistis (dataset_siswa.csv) dibangun sebanyak 300 data siswa dengan distribusi kelas "
        "seimbang (100 Rendah, 100 Sedang, 100 Tinggi) menggunakan skrip train_model.py. Dataset dirancang memuat "
        "variasi alami — termasuk pola siswa yang mengerjakan kuis terlalu cepat secara asal sehingga skornya rendah "
        "— agar model benar-benar belajar pola kombinasi fitur dan tidak sekadar menghafal batas skor tunggal.",
    )
    add_styled_table(
        doc,
        ["Nama Fitur", "Tipe / Rentang", "Sumber Pengambilan di Aplikasi Flask"],
        [
            ["skor_kuis", "Integer (0 – 100)", "Dihitung otomatis dari 10 soal pilihan ganda di halaman /kuis."],
            ["waktu_pengerjaan", "Integer (detik)", "Diukur otomatis oleh timer JavaScript selama pengerjaan kuis."],
            ["jumlah_hint", "Integer (0 – 5)", "Dihitung otomatis dari klik tombol 'Tampilkan Petunjuk' di kuis."],
            ["waktu_baca_materi", "Integer (detik)", "Diukur otomatis oleh timer JavaScript saat membuka halaman /materi."],
        ],
        caption="Tabel 3.2 Spesifikasi Fitur Masukan Model Prediksi",
        col_widths=[3.6, 3.2, 7.2],
    )

    add_section_heading(doc, "3.5 Perancangan Antarmuka Pengguna dan Rencana Pengujian")
    add_body_p(
        doc,
        "Antarmuka aplikasi dirancang dengan tema warna biru dongker (#0F2544) dan hijau toska (#0D9488) yang "
        "kontras dan ramah mata, dilengkapi blok kode gelap bergaya editor pemrograman (Consolas). Pengujian sistem "
        "mencakup dua tahap: (1) Pengujian Fungsional (Black-Box Testing) menggunakan skrip otomatis test_app.py untuk "
        "memverifikasi seluruh rute, sub-bab materi, 3 skenario adaptasi, dan pembatasan kuis kelas Tinggi; serta "
        "(2) Pengujian Usability terbatas pada minimal 10 responden menggunakan kuesioner Skala Likert 1–5 melalui Google Forms.",
    )

    # =========================================================================
    # BAB IV. HASIL DAN PEMBAHASAN
    # =========================================================================
    add_chapter_title(doc, "BAB IV", "HASIL DAN PEMBAHASAN")

    add_section_heading(doc, "4.1 Hasil Pembangunan dan Evaluasi Model AI (Tugas 4)")
    add_body_p(
        doc,
        f"Skrip train_model.py membagi {eval_data['jumlah_data_total']} data siswa secara stratified menjadi "
        f"{eval_data['jumlah_data_latih']} data latih (80%) dan {eval_data['jumlah_data_uji']} data uji (20%, "
        "masing-masing 20 data per kelas). Hasil perbandingan tiga algoritma klasifikasi pada data uji ditunjukkan "
        "pada Tabel 4.1.",
    )

    comp_rows = [
        [
            m["nama_model"] + (" (Model Aktif)" if m["nama_model"] == eval_data["model_utama"] else ""),
            f"{m['accuracy']:.2f}%",
            f"{m['precision']:.2f}%",
            f"{m['recall']:.2f}%",
            f"{m['f1_score']:.2f}%",
        ]
        for m in eval_data["perbandingan_model"]
    ]
    add_styled_table(
        doc,
        ["Algoritma Klasifikasi", "Accuracy", "Precision (Macro)", "Recall (Macro)", "F1-Score (Macro)"],
        comp_rows,
        caption="Tabel 4.1 Perbandingan Performa Model Prediksi pada 60 Data Uji",
        col_widths=[4.8, 2.2, 2.4, 2.3, 2.3],
    )

    add_body_p(
        doc,
        "Berdasarkan Tabel 4.1, Random Forest Classifier mencapai akurasi tertinggi sebesar 96,67% (F1-Score 96,62%), "
        "mengungguli Decision Tree tunggal (93,33%) dan menyamai Gaussian Naive Bayes (96,67%). Random Forest dipilih "
        "sebagai model utama yang disimpan ke models/model_adaptif.pkl karena sifat ensemble-nya lebih stabil terhadap "
        "variasi input pengguna serta mampu menjelaskan kontribusi tiap fitur melalui nilai feature importance.",
    )

    cm = eval_data["metrik_utama"]["confusion_matrix"]
    kelas = eval_data["kelas"]
    cm_rows = [[kelas[i], str(cm[i][0]), str(cm[i][1]), str(cm[i][2])] for i in range(len(kelas))]
    add_styled_table(
        doc,
        ["Kelas Aktual \\ Prediksi", "Prediksi Rendah", "Prediksi Sedang", "Prediksi Tinggi"],
        cm_rows,
        caption="Tabel 4.2 Confusion Matrix Model Random Forest (60 Data Uji)",
        col_widths=[4.4, 3.2, 3.2, 3.2],
    )

    add_body_p(
        doc,
        "Tabel 4.2 memperlihatkan bahwa seluruh data aktual kelas Rendah (20/20) dan kelas Tinggi (20/20) berhasil "
        "diprediksi secara tepat (recall 100%). Pada kelas Sedang, 18 dari 20 data diprediksi tepat (recall 90%), "
        "dengan hanya 2 data perbatasan yang bergeser ke kelas bersebelahan. Tidak ditemukan kesalahan fatal berupa "
        "siswa kelas Rendah yang terprediksi sebagai Tinggi maupun sebaliknya.",
    )

    fi_rows = [
        [str(i + 1), fi["fitur"], f"{fi['bobot']:.2f}%"]
        for i, fi in enumerate(eval_data["feature_importance"])
    ]
    add_styled_table(
        doc,
        ["Peringkat", "Fitur Masukan", "Bobot Kontribusi (Feature Importance)"],
        fi_rows,
        caption="Tabel 4.3 Bobot Kontribusi Fitur pada Model Random Forest",
        col_widths=[2.5, 5.5, 6.0],
    )

    add_section_heading(doc, "4.2 Implementasi Antarmuka Aplikasi")
    add_body_p(
        doc,
        "Prototipe aplikasi web PyAdapt Gorontalo berhasil diimplementasikan menggunakan Python Flask dan dijalankan "
        "pada alamat lokal http://127.0.0.1:5000. Berikut dokumentasi tampilan keenam halaman utama aplikasi:",
    )
    add_screenshot_box(doc, "Gambar 4.1 Tampilan Halaman Utama (Beranda)", "Ambil screenshot halaman http://127.0.0.1:5000 (form identitas siswa, ringkasan akurasi model, dan penjelasan 3 mekanisme adaptasi).")
    add_screenshot_box(doc, "Gambar 4.2 Tampilan Halaman Materi & Navigasi Sub-Bab (1.1–4.3)", "Ambil screenshot halaman /materi yang memperlihatkan timer durasi baca, Daftar Bab & Sub-Bab, serta contoh kode Python.")
    add_screenshot_box(doc, "Gambar 4.3 Tampilan Halaman Kuis Interaktif (Timer & Hint)", "Ambil screenshot halaman /kuis yang menampilkan soal kode Python, timer pengerjaan, dan kotak petunjuk (Hint) yang terbuka.")
    add_screenshot_box(doc, "Gambar 4.4 Tampilan Halaman Hasil Belajar & Probabilitas Prediksi AI", "Ambil screenshot halaman /hasil yang memperlihatkan skor kuis, 4 fitur input, badge prediksi AI, grafik probabilitas, dan tabel pembahasan.")
    add_screenshot_box(doc, "Gambar 4.5 Tampilan Halaman Rekomendasi Adaptif", "Ambil screenshot halaman /rekomendasi (tampilkan minimal 2 contoh berbeda, misal kelas Rendah vs kelas Tinggi dengan badge 'Kuis Tuntas').")
    add_screenshot_box(doc, "Gambar 4.6 Tampilan Halaman Evaluasi Model Tugas 4", "Ambil screenshot halaman /evaluasi yang menampilkan tabel perbandingan 3 model, feature importance, dan confusion matrix.")

    add_section_heading(doc, "4.3 Bukti Integrasi Model AI dan Mekanisme Adaptasi")
    add_body_p(
        doc,
        "Sesuai ketentuan proyek akhir, model prediksi Tugas 4 benar-benar dimuat dan dipanggil secara langsung oleh "
        "aplikasi Flask setiap kali siswa mengirimkan jawaban kuis. Berikut cuplikan fungsi pemanggilan model pada file app.py:",
    )
    add_code_box(
        doc,
        'def predict_kemampuan(skor_kuis, waktu_pengerjaan, jumlah_hint, waktu_baca_materi):\n'
        '    model, _ = load_ai_artifacts()\n'
        '    input_df = pd.DataFrame([{\n'
        '        "skor_kuis": int(skor_kuis),\n'
        '        "waktu_pengerjaan": max(10, int(waktu_pengerjaan)),\n'
        '        "jumlah_hint": max(0, min(5, int(jumlah_hint))),\n'
        '        "waktu_baca_materi": max(10, int(waktu_baca_materi)),\n'
        '    }], columns=FEATURE_COLUMNS)\n'
        '    prediksi = str(model.predict(input_df)[0])\n'
        '    proba_values = model.predict_proba(input_df)[0]\n'
        '    probabilitas = {str(k): round(float(p) * 100, 1) for k, p in zip(model.classes_, proba_values)}\n'
        '    return prediksi, probabilitas',
        caption="Potongan Kode 4.1 Pemanggilan Langsung Model Random Forest pada app.py",
    )
    add_body_p(
        doc,
        "Selain itu, mekanisme pembatasan kuis diterapkan pada rute /kuis di app.py: apabila sesi siswa sudah "
        "mencatat prediksi kelas 'Tinggi', tombol pengulangan kuis pada antarmuka disembunyikan dan akses langsung "
        "ke URL /kuis dialihkan kembali ke halaman /hasil disertai notifikasi ketuntasan.",
    )

    add_section_heading(doc, "4.4 Hasil Pengujian Fungsional (Black-Box Testing)")
    add_body_p(
        doc,
        "Pengujian fungsional dilakukan secara otomatis menggunakan Flask test_client melalui skrip test_app.py "
        "maupun secara manual melalui browser. Seluruh 10 kasus uji dinyatakan berhasil (100% pass) sebagaimana "
        "dirangkum pada Tabel 4.4.",
    )
    add_styled_table(
        doc,
        ["No", "Skenario Pengujian", "Hasil yang Diharapkan", "Hasil Aktual", "Status"],
        [
            ["1", "Membuka Halaman Utama (/)", "Halaman beranda & form identitas tampil (HTTP 200)", "Sesuai harapan", "Valid"],
            ["2", "Membuka Halaman Materi (/materi)", "Daftar Bab & Sub-Bab (1.1–4.3), kode, dan timer tampil", "Sesuai harapan", "Valid"],
            ["3", "Navigasi Sub-Bab Materi", "Klik tautan sub-bab melompat tepat ke bagian materi", "Sesuai harapan", "Valid"],
            ["4", "Membuka Halaman Kuis (/kuis)", "10 soal, timer kuis, dan tombol Hint berfungsi", "Sesuai harapan", "Valid"],
            ["5", "Skenario Prediksi Rendah (skor=20, 400 dtk, 4 hint)", "Model memprediksi 'Rendah' -> Mode Penguatan Dasar", "Sesuai harapan", "Valid"],
            ["6", "Skenario Prediksi Sedang (skor=60, 260 dtk, 2 hint)", "Model memprediksi 'Sedang' -> Mode Latihan Terarah", "Sesuai harapan", "Valid"],
            ["7", "Skenario Prediksi Tinggi (skor=90, 140 dtk, 0 hint)", "Model memprediksi 'Tinggi' -> Mode Pengayaan", "Sesuai harapan", "Valid"],
            ["8", "Pembatasan Ulang Kuis Kelas Tinggi", "Tombol ulang disembunyikan & GET /kuis redirect ke /hasil", "Sesuai harapan", "Valid"],
            ["9", "Akses Ulang Kuis Kelas Rendah & Sedang", "Tombol Ulangi Kuis tersedia & /kuis terbuka (HTTP 200)", "Sesuai harapan", "Valid"],
            ["10", "Membuka Halaman Evaluasi (/evaluasi)", "Perbandingan 3 model, confusion matrix, & feature importance tampil", "Sesuai harapan", "Valid"],
        ],
        caption="Tabel 4.4 Hasil Pengujian Fungsional (Black-Box Testing)",
        col_widths=[0.9, 4.2, 4.3, 2.7, 1.9],
    )

    add_section_heading(doc, "4.5 Hasil Pengujian Usability (12 Responden) dan Perbaikan Produk")
    add_body_p(
        doc,
        f"Pengujian usability dilaksanakan secara terbatas kepada {n_resp} responden mahasiswa Program Studi "
        "Pendidikan Teknologi Informasi yang telah mencoba seluruh alur aplikasi PyAdapt Gorontalo secara langsung. "
        f"Berdasarkan catatan kuesioner, seluruh tiga kelas prediksi AI berhasil diuji oleh responden dengan distribusi "
        f"{pred_counts.get('Rendah', 0)} responden memperoleh prediksi Rendah, "
        f"{pred_counts.get('Sedang', 0)} responden memperoleh prediksi Sedang, dan "
        f"{pred_counts.get('Tinggi', 0)} responden memperoleh prediksi Tinggi.",
    )
    add_body_p(
        doc,
        f"Pengumpulan data dilakukan melalui kuesioner daring Google Forms ({GOOGLE_FORM_URL}) menggunakan 10 pernyataan "
        "Skala Likert 1–5 dan 2 pertanyaan masukan kualitatif. Rekapitulasi hasil penilaian seluruh 12 responden disajikan pada Tabel 4.5.",
        space_after=6,
    )

    add_styled_table(
        doc,
        ["Kode", "Indikator Pernyataan Usability", "Total Skor", "Persentase & Kategori"],
        usability_rows,
        caption=f"Tabel 4.5 Rekapitulasi Hasil Pengujian Usability (N = {n_resp} Responden)",
        col_widths=[1.8, 6.8, 2.2, 3.2],
    )

    add_body_p(
        doc,
        f"Berdasarkan Tabel 4.5, total skor perolehan mencapai {grand_total} dari skor maksimal {grand_max} "
        f"(12 responden x 10 pernyataan x 5), sehingga menghasilkan persentase kelayakan keseluruhan sebesar "
        f"{grand_pct:.2f}% dengan kategori '{grand_cat}' (rentang 81%–100%). Indikator dengan skor tertinggi adalah "
        "P9 mengenai kesesuaian rekomendasi adaptif dan pembatasan ulang kuis kelas Tinggi (91,67%), diikuti oleh P7 "
        "mengenai fitur timer & Hint serta P8 mengenai kejelasan hasil prediksi AI dan probabilitas (masing-masing 85,00%).",
    )
    add_body_p(
        doc,
        "Adapun rangkuman masukan kualitatif dari 12 responden menunjukkan bahwa fitur yang paling disukai meliputi "
        "fitur kuis interaktif, rekomendasi adaptif berbasis AI, materi pemrograman, dan tampilan beranda. Sementara itu, "
        "saran perbaikan yang muncul dari responden meliputi: (1) penyempurnaan antarmuka (UI) agar lebih menarik dan tidak "
        "terlalu padat teks pada halaman materi, serta (2) penambahan fitur login akun siswa. Menindaklanjuti masukan "
        "tersebut serta monitoring dosen pada Minggu ke-15, telah dilakukan perbaikan struktur halaman materi dengan "
        "penambahan navigasi Daftar Bab & Sub-Bab (1.1–4.3) dan penerapan pembatasan pengulangan kuis untuk kelas Tinggi, "
        "sedangkan fitur autentikasi akun permanen direkomendasikan sebagai pengembangan tahap berikutnya.",
    )

    # =========================================================================
    # BAB V. PENUTUP
    # =========================================================================
    add_chapter_title(doc, "BAB V", "PENUTUP")

    add_section_heading(doc, "5.1 Kesimpulan")
    add_bullet(doc, "Model prediksi Random Forest Classifier (Tugas 4) berhasil dilatih menggunakan 300 data simulasi realistis dengan akurasi uji sebesar 96,67% (F1-Score 96,62%) dan telah diintegrasikan secara langsung ke dalam aplikasi web Flask melalui file models/model_adaptif.pkl.")
    add_bullet(doc, "Prototipe PyAdapt Gorontalo berhasil mengimplementasikan mekanisme adaptasi nyata yang memetakan hasil prediksi AI ke tiga strategi belajar berbeda (Mode Penguatan Dasar untuk kelas Rendah, Mode Latihan Terarah untuk kelas Sedang, dan Mode Pengayaan Lanjutan tanpa perlu mengulang kuis untuk kelas Tinggi).")
    add_bullet(doc, f"Hasil pengujian fungsional (black-box testing) pada seluruh 10 skenario uji mencapai tingkat keberhasilan 100% valid, sedangkan pengujian usability pada {n_resp} responden memperoleh skor kelayakan sebesar {grand_pct:.2f}% (kategori {grand_cat}), dengan skor tertinggi pada kesesuaian rekomendasi adaptif (91,67%).")

    add_section_heading(doc, "5.2 Saran")
    add_bullet(doc, "Mengembangkan komponen opsional Student Model dan Domain Model berbasis basis data (seperti SQLite atau PostgreSQL) agar riwayat perkembangan belajar tiap siswa tersimpan permanen lintas sesi.")
    add_bullet(doc, "Mengumpulkan data interaksi riil dari siswa SMK/SMA di Provinsi Gorontalo untuk melatih ulang (retraining) model prediksi agar semakin representatif terhadap kondisi lapangan.")
    add_bullet(doc, "Memperluas cakupan materi Dasar Pemrograman Python ke topik lanjutan seperti fungsi, struktur data (list/dictionary), serta menambahkan compiler/sandbox kode interaktif di browser.")

    # =========================================================================
    # DAFTAR PUSTAKA
    # =========================================================================
    add_chapter_title(doc, "DAFTAR PUSTAKA", "")
    refs = [
        "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.",
        "Brusilovsky, P., & Peylo, C. (2003). Adaptive and intelligent web-based educational systems. International Journal of Artificial Intelligence in Education, 13(2–4), 159–172.",
        "Grinberg, M. (2018). Flask Web Development: Developing Web Applications with Python (2nd ed.). O'Reilly Media.",
        "Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.",
        "Russell, S., & Norvig, P. (2021). Artificial Intelligence: A Modern Approach (4th ed.). Pearson.",
        "Sugiyono. (2019). Metode Penelitian Kuantitatif, Kualitatif, dan R&D. Bandung: Alfabeta.",
    ]
    for ref in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.first_line_indent = Cm(-1.0)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # =========================================================================
    # LAMPIRAN
    # =========================================================================
    add_chapter_title(doc, "LAMPIRAN", "")

    add_section_heading(doc, "Lampiran 1. Tautan Luaran Proyek")
    add_bullet(doc, "[Tempelkan tautan GitHub / GitLab repositori proyek Anda di sini]", bold_prefix="Repositori Kode Sumber: ")
    add_bullet(doc, "[Tempelkan tautan Google Drive / YouTube video demo berdurasi 5–8 menit di sini]", bold_prefix="Video Demonstrasi: ")
    add_bullet(doc, GOOGLE_FORM_URL, bold_prefix="Kuesioner Uji Usability (Google Forms): ")

    add_section_heading(doc, "Lampiran 2. Cuplikan Dataset Simulasi (10 Data Pertama dari 300 Siswa)")
    sample_rows = [
        [
            str(row["id_siswa"]),
            str(row["skor_kuis"]),
            str(row["waktu_pengerjaan"]),
            str(row["jumlah_hint"]),
            str(row["waktu_baca_materi"]),
            str(row["tingkat_kemampuan"]),
        ]
        for _, row in df_sample.iterrows()
    ]
    add_styled_table(
        doc,
        ["ID", "Skor Kuis", "Waktu Kuis (dtk)", "Jml Hint", "Waktu Baca (dtk)", "Tingkat Kemampuan"],
        sample_rows,
        caption="Tabel L.1 Cuplikan Dataset Pelatihan Model Prediksi (dataset_siswa.csv)",
        col_widths=[1.6, 2.2, 2.8, 1.8, 2.8, 2.8],
    )

    add_section_heading(doc, f"Lampiran 3. Rekapitulasi & Dokumentasi Pengujian Usability ({n_resp} Responden)")
    resp_rows = []
    for idx, row in df_usab.iterrows():
        skor_r = int(sum(row[col] for col in likert_cols))
        pct_r = (skor_r / 50.0) * 100.0
        resp_rows.append([
            str(idx + 1),
            str(row.iloc[1]).strip(),
            str(row.iloc[4]).strip(),
            f"{skor_r} / 50",
            f"{pct_r:.1f}%",
        ])
    add_styled_table(
        doc,
        ["No", "Nama / Inisial Responden", "Prediksi AI", "Skor (Maks 50)", "Persentase"],
        resp_rows,
        caption=f"Tabel L.2 Rekapitulasi Jawaban Individual {n_resp} Responden Uji Usability",
        col_widths=[1.2, 5.2, 2.4, 2.8, 2.4],
    )
    add_screenshot_box(
        doc,
        "Gambar L.1 Bukti Rekapitulasi Jawaban Google Forms & Dokumentasi Uji Coba Responden",
        "Sisipkan tangkapan layar ringkasan respons Google Forms (12 responden) beserta 1–2 foto dokumentasi saat responden mencoba aplikasi.",
    )

    os.makedirs(DOCS_DIR, exist_ok=True)
    doc.save(OUTPUT_DOCX)
    print(f"Berhasil membuat laporan Word: {OUTPUT_DOCX}")
    print(f"Total paragraf: {len(doc.paragraphs)} | Total tabel: {len(doc.tables)}")


if __name__ == "__main__":
    build_report()
