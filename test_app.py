"""
Pengujian Fungsional Otomatis (Black-Box Testing)
Memverifikasi seluruh halaman, alur sesi, integrasi model AI, dan 3 skenario adaptasi.
"""

from app import app
from data.konten import SOAL_KUIS


def build_quiz_payload(num_correct: int, waktu_pengerjaan: int, jumlah_hint: int) -> dict:
    payload = {
        "waktu_pengerjaan": str(waktu_pengerjaan),
        "jumlah_hint": str(jumlah_hint),
    }
    for idx, soal in enumerate(SOAL_KUIS):
        if idx < num_correct:
            payload[f"soal_{soal['id']}"] = soal["jawaban"]
        else:
            wrong_choice = next(k for k in soal["pilihan"].keys() if k != soal["jawaban"])
            payload[f"soal_{soal['id']}"] = wrong_choice
    return payload


def run_tests():
    app.config["TESTING"] = True
    client = app.test_client()

    # 1. Uji halaman statis, sub-bab materi, & evaluasi model
    for route in ["/", "/materi", "/kuis", "/evaluasi"]:
        resp = client.get(route)
        assert resp.status_code == 200, f"Gagal membuka {route}: {resp.status_code}"
    html_materi = client.get("/materi").get_data(as_text=True)
    for sub_code in ["1.1", "1.2", "2.1", "3.1", "4.3"]:
        assert sub_code in html_materi, f"Sub-bab {sub_code} tidak tampil di /materi!"
    print("[OK] Halaman Beranda, Materi (beserta Sub-Bab 1.1-4.3), Kuis, dan Evaluasi Model mengembalikan HTTP 200.")

    # 2. Uji 3 skenario adaptasi (Rendah, Sedang, Tinggi) + pembatasan ulang kuis untuk Tinggi
    scenarios = [
        ("Rendah", 2, 400, 4, 70, "Mode Penguatan Dasar"),
        ("Sedang", 6, 260, 2, 180, "Mode Latihan Terarah"),
        ("Tinggi", 9, 140, 0, 240, "Mode Pengayaan"),
    ]

    for expected_level, benar, waktu_kuis, hint, waktu_baca, expected_text in scenarios:
        with app.test_client() as c:
            r1 = c.post("/", data={"nama_siswa": f"Uji {expected_level}", "sekolah": "SMKN 1 Gorontalo"}, follow_redirects=True)
            assert r1.status_code == 200

            r2 = c.post("/materi", data={"waktu_baca_materi": str(waktu_baca)}, follow_redirects=True)
            assert r2.status_code == 200

            payload = build_quiz_payload(benar, waktu_kuis, hint)
            r3 = c.post("/kuis", data=payload, follow_redirects=True)
            assert r3.status_code == 200
            html_hasil = r3.get_data(as_text=True)
            assert f"Prediksi Kemampuan: {expected_level}" in html_hasil, (
                f"Skenario {expected_level} gagal diprediksi sesuai ekspektasi!"
            )

            r4 = c.get("/rekomendasi")
            assert r4.status_code == 200
            html_rek = r4.get_data(as_text=True)
            assert expected_text in html_rek, (
                f"Rekomendasi untuk {expected_level} tidak memuat '{expected_text}'!"
            )

            if expected_level == "Tinggi":
                assert "Ulangi Kuis" not in html_hasil, "Tombol Ulangi Kuis seharusnya disembunyikan untuk kelas Tinggi!"
                assert "Coba Kuis Lagi" not in html_rek, "Tombol Coba Kuis Lagi seharusnya disembunyikan untuk kelas Tinggi!"
                r_block = c.get("/kuis", follow_redirects=False)
                assert r_block.status_code == 302 and "/hasil" in r_block.headers["Location"], (
                    "Akses langsung /kuis untuk kelas Tinggi seharusnya dibatasi (redirect ke /hasil)!"
                )
            else:
                assert "Ulangi Kuis" in html_hasil, f"Tombol Ulangi Kuis harus tersedia untuk kelas {expected_level}!"
                assert c.get("/kuis").status_code == 200, f"Kelas {expected_level} harus tetap bisa mengulangi kuis!"

            print(
                f"[OK] Skenario {expected_level:<6} (skor={benar*10}, waktu={waktu_kuis}s, hint={hint}) "
                f"-> Prediksi: {expected_level} | Rekomendasi: {expected_text}"
            )

    print("[OK] Pembatasan kuis untuk kelas Tinggi berhasil diverifikasi (tombol disembunyikan & rute /kuis dialihkan).")
    print("\nSELURUH PENGUJIAN FUNGSIONAL BERHASIL (100% PASS).")


if __name__ == "__main__":
    run_tests()
