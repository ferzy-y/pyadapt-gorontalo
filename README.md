# PyAdapt Gorontalo — Prototipe Sistem Pembelajaran Adaptif Berbasis AI (Flask)

Prototipe proyek akhir mata kuliah **Kecerdasan Buatan dan Pembelajaran Adaptif (EAF604053)**, Program Studi S1 Pendidikan Teknologi Informasi, Universitas Negeri Gorontalo.

## Gambaran Umum
- **Topik Pembelajaran:** Dasar Pemrograman Python (*Percabangan `if-elif-else` & Perulangan `for`/`while`*)
- **Konteks Kasus:** Satuan Pendidikan SMK/SMA di Provinsi Gorontalo (contoh: SMKN 1 Gorontalo — Jurusan PPLG)
- **Model AI (Tugas 4):** `Random Forest Classifier` (dibandingkan dengan `Decision Tree` dan `Gaussian Naive Bayes`)
- **Framework Aplikasi:** Python Flask (web sederhana)

## Fitur Utama (5 Halaman Wajib + Evaluasi Model)
1. **Halaman Utama (`/`):** Identitas aplikasi, input profil siswa, penjelasan mekanisme adaptasi, dan ringkasan akurasi model AI.
2. **Halaman Materi (`/materi`):** 4 bagian materi dasar pemrograman Python lengkap dengan contoh kode, output, studi kasus lokal Gorontalo, dan timer durasi membaca otomatis.
3. **Halaman Kuis (`/kuis`):** 10 soal pilihan ganda dengan potongan kode Python, timer pengerjaan otomatis, dan tombol *Hint* (petunjuk) yang tercatat otomatis.
4. **Halaman Hasil (`/hasil`):** Menampilkan skor kuis, fitur input yang dikirim ke AI (`skor_kuis`, `waktu_pengerjaan`, `jumlah_hint`, `waktu_baca_materi`), hasil prediksi kemampuan (`Rendah`/`Sedang`/`Tinggi`), probabilitas kelas secara *real-time*, dan pembahasan jawaban.
5. **Halaman Rekomendasi (`/rekomendasi`):** Menyajikan materi & latihan interaktif yang disesuaikan secara otomatis berdasarkan hasil prediksi AI:
   - **Rendah:** Penguatan dasar (analogi sederhana, bedah kode, latihan terbimbing).
   - **Sedang:** Latihan terarah (tips *debugging* `break`/`continue`, studi kasus tarif bentor/UMKM Gorontalo).
   - **Tinggi:** Pengayaan & tantangan lanjutan (*nested loop* dan *mini-project* kasir kantin).
6. **Halaman Evaluasi Model (`/evaluasi`):** Menampilkan hasil evaluasi model Tugas 4 (perbandingan 3 algoritma, *feature importance*, dan *confusion matrix*).

## Cara Menjalankan
1. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Buat dataset simulasi & latih model AI:**
   ```bash
   python train_model.py
   ```
   Perintah ini akan membuat `dataset_siswa.csv` (300 data siswa), menyimpan model terlatih ke `models/model_adaptif.pkl`, dan menyimpan hasil evaluasi ke `models/evaluasi_model.json`.
3. **Jalankan server Flask:**
   ```bash
   python app.py
   ```
4. Buka browser dan akses: `http://127.0.0.1:5000`

## Struktur Proyek
```text
adaptive-programming-flask/
├── app.py                  # Aplikasi Flask + integrasi langsung model AI
├── train_model.py          # Generator dataset simulasi & pelatihan/evaluasi model
├── dataset_siswa.csv       # Dataset simulasi 300 siswa
├── models/
│   ├── model_adaptif.pkl   # Model Random Forest terlatih
│   └── evaluasi_model.json # Hasil evaluasi model Tugas 4
├── data/
│   └── konten.py           # Materi inti, 10 soal kuis, dan 3 level rekomendasi adaptif
├── templates/              # 6 template HTML (Beranda, Materi, Kuis, Hasil, Rekomendasi, Evaluasi)
├── static/                 # CSS mandiri (tanpa CDN) & JS (timer, hint, latihan interaktif)
└── requirements.txt
```
