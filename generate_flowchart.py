"""
Generator Flowchart Sistem PyAdapt Gorontalo (PNG Resolusi Tinggi)
Menghasilkan docs/flowchart_pyadapt.png untuk disisipkan pada Gambar 3.1 Laporan Proyek Akhir.
"""

import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(BASE_DIR, "docs")
OUTPUT_PNG = os.path.join(DOCS_DIR, "flowchart_pyadapt.png")


def load_font(size: int, bold: bool = False):
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_centered_text(draw: ImageDraw.ImageDraw, cx: int, cy: int, lines: list[str], font, fill, line_gap: int = 6):
    heights = []
    widths = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        widths.append(bbox[2] - bbox[0])
        heights.append(bbox[3] - bbox[1])
    total_h = sum(heights) + line_gap * (len(lines) - 1)
    y = cy - total_h // 2
    for line, w, h in zip(lines, widths, heights):
        draw.text((cx - w // 2, y), line, font=font, fill=fill)
        y += h + line_gap


def draw_arrow(draw: ImageDraw.ImageDraw, points: list[tuple[int, int]], color="#334155", width=4):
    for i in range(len(points) - 1):
        draw.line([points[i], points[i + 1]], fill=color, width=width)
    # Arrowhead at last segment
    x1, y1 = points[-2]
    x2, y2 = points[-1]
    dx = x2 - x1
    dy = y2 - y1
    length = max(1.0, (dx ** 2 + dy ** 2) ** 0.5)
    ux, uy = dx / length, dy / length
    size = 14
    px, py = -uy, ux
    tip = (x2, y2)
    left = (x2 - ux * size + px * (size * 0.55), y2 - uy * size + py * (size * 0.55))
    right = (x2 - ux * size - px * (size * 0.55), y2 - uy * size - py * (size * 0.55))
    draw.polygon([tip, left, right], fill=color)


def draw_box(draw, cx, cy, w, h, title, subtitle_lines, fill, outline, title_color, sub_color, radius=18):
    x0, y0 = cx - w // 2, cy - h // 2
    x1, y1 = cx + w // 2, cy + h // 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill, outline=outline, width=3)
    f_title = load_font(24, bold=True)
    f_sub = load_font(20, bold=False)
    if subtitle_lines:
        draw_centered_text(draw, cx, y0 + 34, [title], f_title, title_color)
        draw_centered_text(draw, cx, y0 + 34 + (h - 46) // 2 + 6, subtitle_lines, f_sub, sub_color, line_gap=5)
    else:
        draw_centered_text(draw, cx, cy, [title], f_title, title_color)


def draw_diamond(draw, cx, cy, w, h, lines, fill, outline, text_color):
    pts = [(cx, cy - h // 2), (cx + w // 2, cy), (cx, cy + h // 2), (cx - w // 2, cy)]
    draw.polygon(pts, fill=fill, outline=outline)
    # Draw thicker border
    for i in range(4):
        draw.line([pts[i], pts[(i + 1) % 4]], fill=outline, width=3)
    f = load_font(21, bold=True)
    draw_centered_text(draw, cx, cy, lines, f, text_color, line_gap=4)


def draw_label_pill(draw, cx, cy, text, bg, fg):
    f = load_font(18, bold=True)
    bbox = draw.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 14, 6
    draw.rounded_rectangle(
        [cx - tw // 2 - pad_x, cy - th // 2 - pad_y, cx + tw // 2 + pad_x, cy + th // 2 + pad_y],
        radius=12,
        fill=bg,
        outline=fg,
        width=2,
    )
    draw.text((cx - tw // 2, cy - th // 2 - 2), text, font=f, fill=fg)


def generate():
    W, H = 1600, 2120
    img = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    # Header banner
    draw.rectangle([0, 0, W, 118], fill="#0F2544")
    draw_centered_text(
        draw,
        W // 2,
        46,
        ["FLOWCHART SISTEM PEMBELAJARAN ADAPTIF PYADAPT GORONTALO"],
        load_font(30, bold=True),
        "#FFFFFF",
    )
    draw_centered_text(
        draw,
        W // 2,
        88,
        ["Alur Siswa, Integrasi Model Random Forest (Tugas 4), Mekanisme Adaptasi, & Pembatasan Kelas Tinggi"],
        load_font(20, bold=False),
        "#CBD5E1",
    )

    cx = W // 2  # 800

    # 1. Start
    draw_box(draw, cx, 185, 260, 66, "MULAI", [], "#0D9488", "#0F766E", "#FFFFFF", "#FFFFFF", radius=33)

    # 2. Halaman Utama
    draw_box(
        draw, cx, 315, 680, 108,
        "1. Halaman Utama ( / )",
        ["Siswa mengisi Nama & Asal Sekolah/Kelas (SMK/SMA Gorontalo)"],
        "#EFF6FF", "#1D4ED8", "#0F2544", "#334155",
    )

    # 3. Halaman Materi
    draw_box(
        draw, cx, 480, 740, 122,
        "2. Halaman Materi ( /materi )",
        ["Pelajari Bab 1–4 & Navigasi Sub-Bab (1.1–4.3) Python", "Timer JS otomatis mencatat fitur: waktu_baca_materi"],
        "#EFF6FF", "#1D4ED8", "#0F2544", "#334155",
    )

    # 4. Decision: Sudah Kelas Tinggi?
    draw_diamond(
        draw, cx, 670, 420, 140,
        ["Status Sesi Sudah", "Kelas Tinggi?"],
        "#FFFBEB", "#D97706", "#92400E",
    )

    # Right branch from Decision 1: Blocked / Tuntas
    draw_box(
        draw, 1300, 670, 440, 122,
        "Kuis Tuntas (Dibatasi)",
        ["Akses /kuis dialihkan ke /hasil", "Tidak perlu mengulangi kuis"],
        "#ECFDF5", "#059669", "#065F46", "#047857",
    )

    # 5. Halaman Kuis
    draw_box(
        draw, cx, 875, 760, 128,
        "3. Halaman Kuis Interaktif ( /kuis )",
        ["Siswa mengerjakan 10 soal Percabangan & Perulangan Python", "Sistem otomatis mencatat: skor_kuis, waktu_pengerjaan, jumlah_hint"],
        "#EFF6FF", "#1D4ED8", "#0F2544", "#334155",
    )

    # 6. Model Prediksi AI
    draw_box(
        draw, cx, 1070, 820, 132,
        "4. Proses Prediksi Model AI (models/model_adaptif.pkl)",
        ["Random Forest Classifier (Akurasi 96,67%) memanggil predict() & predict_proba()", "Input 4 Fitur: [skor_kuis, waktu_pengerjaan, jumlah_hint, waktu_baca_materi]"],
        "#0F2544", "#0F2544", "#FFFFFF", "#DBEAFE",
    )

    # 7. Halaman Hasil
    draw_box(
        draw, cx, 1265, 760, 122,
        "5. Halaman Hasil Belajar & Prediksi AI ( /hasil )",
        ["Menampilkan Skor Kuis, Kategori Kemampuan, Grafik Probabilitas,", "serta Tabel Pembahasan 10 Jawaban Kuis"],
        "#F0FDFA", "#0D9488", "#0F2544", "#334155",
    )

    # 8. Decision: Hasil Prediksi AI?
    draw_diamond(
        draw, cx, 1465, 420, 140,
        ["Hasil Prediksi", "Kemampuan AI?"],
        "#F5F3FF", "#6D28D9", "#4C1D95",
    )

    # 9. Three Adaptive Recommendation Boxes
    y_rek = 1735
    draw_box(
        draw, 290, y_rek, 450, 195,
        "Mode Penguatan Dasar",
        [
            "Rekomendasi Kelas Rendah:",
            "• Analogi lampu lalu lintas Gorontalo",
            "• Bedah range() langkah demi langkah",
            "• 2 latihan dasar interaktif",
        ],
        "#FEF2F2", "#DC2626", "#991B1B", "#7F1D1D",
    )

    draw_box(
        draw, cx, y_rek, 450, 195,
        "Mode Latihan Terarah",
        [
            "Rekomendasi Kelas Sedang:",
            "• Studi kasus UMKM / tarif bentor",
            "• Tips debugging break vs continue",
            "• 2 latihan menengah interaktif",
        ],
        "#FFFBEB", "#D97706", "#92400E", "#78350F",
    )

    draw_box(
        draw, 1310, y_rek, 450, 195,
        "Mode Pengayaan Lanjutan",
        [
            "Rekomendasi Kelas Tinggi:",
            "• Materi Nested Loop & Mini-Project",
            "• 2 latihan lanjutan interaktif",
            "• Kuis Tuntas (Tidak Perlu Ulang)",
        ],
        "#ECFDF5", "#059669", "#065F46", "#047857",
    )

    # 10. End
    draw_box(draw, cx, 2005, 420, 72, "SELESAI / MULAI SESI BARU", [], "#0F2544", "#0F2544", "#FFFFFF", "#FFFFFF", radius=36)

    # Arrows — Main vertical spine
    draw_arrow(draw, [(cx, 218), (cx, 261)])
    draw_arrow(draw, [(cx, 369), (cx, 419)])
    draw_arrow(draw, [(cx, 541), (cx, 600)])
    draw_arrow(draw, [(cx, 740), (cx, 811)])
    draw_label_pill(draw, cx, 774, "Tidak", "#EFF6FF", "#1D4ED8")

    # Right branch from Decision 1 -> Tuntas -> Hasil
    draw_arrow(draw, [(cx + 210, 670), (1080, 670)])
    draw_label_pill(draw, 1040, 635, "Ya", "#ECFDF5", "#059669")
    draw_arrow(draw, [(1300, 731), (1300, 1265), (cx + 380, 1265)], color="#059669")

    draw_arrow(draw, [(cx, 939), (cx, 1004)])
    draw_arrow(draw, [(cx, 1136), (cx, 1204)])
    draw_arrow(draw, [(cx, 1326), (cx, 1395)])

    # Decision 2 -> 3 Adaptive branches
    # Left (Rendah)
    draw_arrow(draw, [(cx - 210, 1465), (290, 1465), (290, 1637)], color="#DC2626")
    draw_label_pill(draw, 430, 1465, "Rendah", "#FEF2F2", "#DC2626")

    # Center (Sedang)
    draw_arrow(draw, [(cx, 1535), (cx, 1637)], color="#D97706")
    draw_label_pill(draw, cx, 1582, "Sedang", "#FFFBEB", "#D97706")

    # Right (Tinggi)
    draw_arrow(draw, [(cx + 210, 1465), (1310, 1465), (1310, 1637)], color="#059669")
    draw_label_pill(draw, 1170, 1465, "Tinggi", "#ECFDF5", "#059669")

    # Loop-back arrow for Rendah & Sedang to retry quiz (left side rail)
    draw_arrow(draw, [(290, 1833), (290, 1895), (50, 1895), (50, 875), (cx - 380, 875)], color="#64748B", width=3)
    draw.line([(cx, 1833), (cx, 1895), (290, 1895)], fill="#64748B", width=3)
    draw_label_pill(draw, 165, 1895, "Ulangi Kuis (Opsional)", "#F8FAFC", "#475569")

    # Down arrows to SELESAI
    draw_arrow(draw, [(cx, 1895), (cx, 1969)], color="#334155")
    draw_arrow(draw, [(1310, 1833), (1310, 2005), (cx + 210, 2005)], color="#059669")

    os.makedirs(DOCS_DIR, exist_ok=True)
    img.save(OUTPUT_PNG)
    print(f"Flowchart PNG berhasil dibuat: {OUTPUT_PNG} ({W}x{H})")


if __name__ == "__main__":
    generate()
