"""
Aplikasi Web Flask: Prototipe Sistem Pembelajaran Adaptif Berbasis Kecerdasan Buatan
Topik: Dasar Pemrograman Python (Percabangan & Perulangan)
Integrasi Model AI: Random Forest Classifier (Tugas 4)
"""

import json
import os
import joblib
import pandas as pd
from flask import Flask, flash, redirect, render_template, request, session, url_for

from data.konten import APP_INFO, MATERI_INTI, REKOMENDASI_ADAPTIF, SOAL_KUIS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "model_adaptif.pkl")
EVAL_PATH = os.path.join(BASE_DIR, "models", "evaluasi_model.json")
FEATURE_COLUMNS = [
    "skor_kuis",
    "waktu_pengerjaan",
    "jumlah_hint",
    "waktu_baca_materi",
]

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "pyadapt-gorontalo-2026-secret")

# Muat model AI & ringkasan evaluasi Tugas 4 saat startup
_model = None
_evaluasi = None


def load_ai_artifacts():
    global _model, _evaluasi
    if _model is None and os.path.exists(MODEL_PATH):
        _model = joblib.load(MODEL_PATH)
    if _evaluasi is None and os.path.exists(EVAL_PATH):
        with open(EVAL_PATH, "r", encoding="utf-8") as f:
            _evaluasi = json.load(f)
    return _model, _evaluasi


def predict_kemampuan(
    skor_kuis: int,
    waktu_pengerjaan: int,
    jumlah_hint: int,
    waktu_baca_materi: int,
) -> tuple[str, dict]:
    """
    Memanggil model prediksi Tugas 4 (Random Forest) secara langsung
    untuk menentukan tingkat kemampuan siswa: Rendah, Sedang, atau Tinggi.
    """
    model, _ = load_ai_artifacts()
    if model is None:
        raise RuntimeError(
            "Model AI belum ditemukan. Jalankan 'python train_model.py' terlebih dahulu."
        )

    input_df = pd.DataFrame(
        [
            {
                "skor_kuis": int(skor_kuis),
                "waktu_pengerjaan": max(10, int(waktu_pengerjaan)),
                "jumlah_hint": max(0, min(5, int(jumlah_hint))),
                "waktu_baca_materi": max(10, int(waktu_baca_materi)),
            }
        ],
        columns=FEATURE_COLUMNS,
    )

    prediksi = str(model.predict(input_df)[0])
    proba_values = model.predict_proba(input_df)[0]
    kelas_order = list(model.classes_)
    probabilitas = {
        str(k): round(float(p) * 100, 1) for k, p in zip(kelas_order, proba_values)
    }
    return prediksi, probabilitas


@app.context_processor
def inject_globals():
    _, evaluasi = load_ai_artifacts()
    hasil_terakhir = session.get("hasil_terakhir")
    is_tinggi = bool(hasil_terakhir and hasil_terakhir.get("prediksi") == "Tinggi")
    return {
        "app_info": APP_INFO,
        "siswa_nama": session.get("nama_siswa", ""),
        "siswa_sekolah": session.get("sekolah", ""),
        "has_result": hasil_terakhir is not None,
        "is_tinggi": is_tinggi,
        "evaluasi_ringkas": evaluasi,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    """1. Halaman Utama (Beranda & Identitas Siswa)"""
    if request.method == "POST":
        nama = request.form.get("nama_siswa", "").strip() or "Siswa SMK Gorontalo"
        sekolah = request.form.get("sekolah", "").strip() or "SMKN 1 Gorontalo"
        session["nama_siswa"] = nama
        session["sekolah"] = sekolah
        session.setdefault("waktu_baca_materi", 120)
        return redirect(url_for("materi"))

    return render_template("index.html")


@app.route("/materi", methods=["GET", "POST"])
def materi():
    """2. Halaman Materi Pembelajaran"""
    if request.method == "POST":
        # Simpan durasi membaca materi yang dicatat oleh JS timer
        try:
            durasi = int(request.form.get("waktu_baca_materi", 120))
        except ValueError:
            durasi = 120
        session["waktu_baca_materi"] = max(15, min(900, durasi))
        return redirect(url_for("kuis"))

    return render_template("materi.html", daftar_materi=MATERI_INTI)


@app.route("/kuis", methods=["GET", "POST"])
def kuis():
    """3. Halaman Kuis & Pemrosesan Prediksi Model AI"""
    hasil_terakhir = session.get("hasil_terakhir")
    if hasil_terakhir and hasil_terakhir.get("prediksi") == "Tinggi":
        flash(
            "Selamat! Hasil belajar Anda sudah berada di kelas Tinggi, sehingga Anda tidak perlu mengulangi kuis. "
            "Silakan pelajari materi pengayaan atau klik 'Mulai Sesi Baru' untuk siswa lain.",
            "success",
        )
        return redirect(url_for("hasil"))

    if request.method == "POST":
        benar = 0
        detail_jawaban = []

        for soal in SOAL_KUIS:
            jawaban_siswa = request.form.get(f"soal_{soal['id']}", "")
            is_benar = jawaban_siswa == soal["jawaban"]
            if is_benar:
                benar += 1
            detail_jawaban.append(
                {
                    "id": soal["id"],
                    "pertanyaan": soal["pertanyaan"],
                    "jawaban_siswa": jawaban_siswa or "-",
                    "jawaban_benar": soal["jawaban"],
                    "is_benar": is_benar,
                    "pembahasan": soal["pembahasan"],
                }
            )

        skor_kuis = int(round((benar / len(SOAL_KUIS)) * 100))

        try:
            waktu_pengerjaan = int(request.form.get("waktu_pengerjaan", 180))
        except ValueError:
            waktu_pengerjaan = 180
        waktu_pengerjaan = max(15, min(900, waktu_pengerjaan))

        try:
            jumlah_hint = int(request.form.get("jumlah_hint", 0))
        except ValueError:
            jumlah_hint = 0
        jumlah_hint = max(0, min(5, jumlah_hint))

        waktu_baca_materi = int(session.get("waktu_baca_materi", 120))

        # Pemanggilan langsung model prediksi Tugas 4
        prediksi, probabilitas = predict_kemampuan(
            skor_kuis=skor_kuis,
            waktu_pengerjaan=waktu_pengerjaan,
            jumlah_hint=jumlah_hint,
            waktu_baca_materi=waktu_baca_materi,
        )

        session["hasil_terakhir"] = {
            "benar": benar,
            "total_soal": len(SOAL_KUIS),
            "skor_kuis": skor_kuis,
            "waktu_pengerjaan": waktu_pengerjaan,
            "jumlah_hint": jumlah_hint,
            "waktu_baca_materi": waktu_baca_materi,
            "prediksi": prediksi,
            "probabilitas": probabilitas,
            "detail_jawaban": detail_jawaban,
        }
        return redirect(url_for("hasil"))

    return render_template("kuis.html", daftar_soal=SOAL_KUIS)


@app.route("/hasil")
def hasil():
    """4. Halaman Hasil Belajar & Prediksi AI"""
    data_hasil = session.get("hasil_terakhir")
    if not data_hasil:
        return redirect(url_for("kuis"))

    rekomendasi_info = REKOMENDASI_ADAPTIF[data_hasil["prediksi"]]
    return render_template(
        "hasil.html",
        hasil=data_hasil,
        rekomendasi_info=rekomendasi_info,
    )


@app.route("/rekomendasi")
def rekomendasi():
    """5. Halaman Rekomendasi Pembelajaran Adaptif"""
    data_hasil = session.get("hasil_terakhir")
    if not data_hasil:
        return redirect(url_for("kuis"))

    level = data_hasil["prediksi"]
    konten_adaptif = REKOMENDASI_ADAPTIF[level]
    return render_template(
        "rekomendasi.html",
        hasil=data_hasil,
        konten=konten_adaptif,
    )


@app.route("/evaluasi")
def evaluasi():
    """Halaman Tambahan: Transparansi Evaluasi Model Prediksi Tugas 4"""
    _, data_eval = load_ai_artifacts()
    return render_template("evaluasi.html", evaluasi=data_eval)


@app.route("/reset")
def reset():
    """Mengatur ulang sesi siswa"""
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    load_ai_artifacts()
    app.run(debug=True, host="0.0.0.0", port=5000)
