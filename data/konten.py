"""
Konten Pembelajaran, Bank Soal Kuis, dan Materi Rekomendasi Adaptif
Topik: Dasar Pemrograman Python (Percabangan & Perulangan)
Konteks: Satuan Pendidikan SMK/SMA di Provinsi Gorontalo
"""

APP_INFO = {
    "nama_aplikasi": "PyAdapt Gorontalo",
    "subjudul": "Prototipe Sistem Pembelajaran Adaptif Dasar Pemrograman Python",
    "mata_pelajaran": "Dasar-Dasar Pemrograman (Informatika / PPLG)",
    "topik": "Struktur Kontrol: Percabangan & Perulangan Python",
    "konteks_sekolah": "SMK/SMA di Provinsi Gorontalo (Contoh: SMKN 1 Gorontalo — Jurusan PPLG)",
    "mata_kuliah": "Kecerdasan Buatan dan Pembelajaran Adaptif (EAF604053)",
    "program_studi": "S1 Pendidikan Teknologi Informasi — Universitas Negeri Gorontalo",
}

MATERI_INTI = [
    {
        "nomor": 1,
        "id_anchor": "bab-1",
        "judul": "Percabangan (if, elif, else)",
        "ringkasan": (
            "Percabangan digunakan agar program dapat mengambil keputusan berdasarkan kondisi tertentu "
            "(bernilai True atau False). Di Python, blok kode di dalam percabangan ditandai dengan indentasi (4 spasi)."
        ),
        "sub_bab": [
            {
                "kode_sub": "1.1",
                "id_anchor": "sub-1-1",
                "judul": "Struktur Dasar if dan else",
                "penjelasan": (
                    "Pernyataan if memeriksa satu kondisi. Jika kondisi bernilai True, blok kode di bawahnya dijalankan; "
                    "jika False, program menjalankan blok else (jika tersedia)."
                ),
            },
            {
                "kode_sub": "1.2",
                "id_anchor": "sub-1-2",
                "judul": "Percabangan Bertingkat dengan elif",
                "penjelasan": (
                    "Jika terdapat lebih dari dua kemungkinan kondisi (misalnya predikat nilai Sangat Baik, Baik, dan Remedial), "
                    "gunakan elif di antara if dan else. Python mengevaluasi kondisi dari atas ke bawah."
                ),
            },
            {
                "kode_sub": "1.3",
                "id_anchor": "sub-1-3",
                "judul": "Aturan Indentasi dan Tanda Titik Dua (:)",
                "penjelasan": (
                    "Setiap baris if, elif, dan else wajib diakhiri tanda titik dua (:), dan isi bloknya menjorok ke kanan "
                    "sebanyak 4 spasi. Indentasi yang tidak konsisten akan memicu IndentationError."
                ),
            },
        ],
        "poin": [
            "if digunakan untuk memeriksa kondisi pertama.",
            "elif (else if) digunakan untuk memeriksa kondisi alternatif jika kondisi sebelumnya bernilai False.",
            "else dijalankan apabila seluruh kondisi di atasnya tidak terpenuhi.",
            "Jangan lupa tanda titik dua (:) di akhir setiap baris if, elif, dan else.",
        ],
        "kode": (
            "# Contoh: Menentukan kategori nilai siswa SMK di Gorontalo\n"
            "nilai = 82\n\n"
            "if nilai >= 85:\n"
            "    print('Predikat: Sangat Baik')\n"
            "elif nilai >= 70:\n"
            "    print('Predikat: Baik')\n"
            "else:\n"
            "    print('Predikat: Perlu Remedial')"
        ),
        "output": "Predikat: Baik",
    },
    {
        "nomor": 2,
        "id_anchor": "bab-2",
        "judul": "Operator Perbandingan & Logika",
        "ringkasan": (
            "Kondisi di dalam percabangan dan perulangan dibentuk menggunakan operator perbandingan "
            "(==, !=, >, <, >=, <=) serta dapat digabungkan dengan operator logika (and, or, not)."
        ),
        "sub_bab": [
            {
                "kode_sub": "2.1",
                "id_anchor": "sub-2-1",
                "judul": "Operator Perbandingan (Relasional)",
                "penjelasan": (
                    "Digunakan untuk membandingkan dua nilai dan menghasilkan tipe boolean (True/False): "
                    "== (sama dengan), != (tidak sama dengan), > (lebih besar), < (lebih kecil), >=, dan <=."
                ),
            },
            {
                "kode_sub": "2.2",
                "id_anchor": "sub-2-2",
                "judul": "Operator Logika (and, or, not)",
                "penjelasan": (
                    "Digunakan untuk menggabungkan beberapa kondisi sekaligus. Operator and mewajibkan semua kondisi True, "
                    "or cukup salah satu True, sedangkan not membalikkan hasil boolean."
                ),
            },
        ],
        "poin": [
            "== mengecek kesamaan nilai (berbeda dengan = yang digunakan untuk mengisi variabel).",
            "and bernilai True hanya jika SEMUA kondisi bernilai True.",
            "or bernilai True jika SALAH SATU kondisi bernilai True.",
            "not membalikkan nilai kebenaran (True menjadi False, dan sebaliknya).",
        ],
        "kode": (
            "# Contoh: Syarat kelulusan praktik pemrograman\n"
            "nilai_ujian = 78\n"
            "kehadiran = 85\n\n"
            "if nilai_ujian >= 75 and kehadiran >= 80:\n"
            "    print('Lulus Mata Pelajaran')\n"
            "else:\n"
            "    print('Belum Lulus')"
        ),
        "output": "Lulus Mata Pelajaran",
    },
    {
        "nomor": 3,
        "id_anchor": "bab-3",
        "judul": "Perulangan for dengan range()",
        "ringkasan": (
            "Perulangan for digunakan untuk menjalankan blok kode secara berulang ketika jumlah "
            "perulangannya sudah diketahui, misalnya menggunakan fungsi range(start, stop, step)."
        ),
        "sub_bab": [
            {
                "kode_sub": "3.1",
                "id_anchor": "sub-3-1",
                "judul": "Cara Kerja Fungsi range(start, stop, step)",
                "penjelasan": (
                    "Parameter start adalah nilai awal (default 0), stop adalah batas akhir yang tidak ikut dicetak, "
                    "dan step adalah selisih kenaikan (default 1)."
                ),
            },
            {
                "kode_sub": "3.2",
                "id_anchor": "sub-3-2",
                "judul": "Iterasi Menelusuri Koleksi Data (List)",
                "penjelasan": (
                    "Selain angka dari range(), perulangan for di Python dapat langsung membaca setiap elemen "
                    "di dalam list, seperti daftar nilai siswa atau daftar nama mata pelajaran."
                ),
            },
        ],
        "poin": [
            "range(5) menghasilkan angka 0, 1, 2, 3, 4 (berhenti sebelum 5).",
            "range(1, 6) menghasilkan angka 1, 2, 3, 4, 5.",
            "range(2, 10, 2) menghasilkan angka genap 2, 4, 6, 8 (langkah +2).",
            "for juga dapat digunakan untuk menelusuri isi list, seperti daftar nama siswa.",
        ],
        "kode": (
            "# Contoh: Menampilkan nomor antrean praktikum Lab Komputer\n"
            "for nomor in range(1, 5):\n"
            "    print('Komputer ke-', nomor)"
        ),
        "output": "Komputer ke- 1\nKomputer ke- 2\nKomputer ke- 3\nKomputer ke- 4",
    },
    {
        "nomor": 4,
        "id_anchor": "bab-4",
        "judul": "Perulangan while & Studi Kasus Lokal Gorontalo",
        "ringkasan": (
            "Perulangan while terus berjalan selama kondisi bernilai True. Pastikan ada pembaruan "
            "variabel di dalam loop agar tidak terjadi infinite loop (perulangan tanpa henti)."
        ),
        "sub_bab": [
            {
                "kode_sub": "4.1",
                "id_anchor": "sub-4-1",
                "judul": "Konsep Perulangan while dan Pencegahan Infinite Loop",
                "penjelasan": (
                    "Berbeda dengan for, while bergantung pada kondisi dinamis. Variabel penghitung atau kondisi "
                    "harus diperbarui di dalam blok loop agar suatu saat bernilai False dan berhenti."
                ),
            },
            {
                "kode_sub": "4.2",
                "id_anchor": "sub-4-2",
                "judul": "Kontrol Alur Loop: break dan continue",
                "penjelasan": (
                    "Perintah break langsung menghentikan seluruh perulangan saat syarat tertentu tercapai, "
                    "sedangkan continue hanya melewati sisa perintah pada iterasi tersebut dan lanjut ke iterasi berikutnya."
                ),
            },
            {
                "kode_sub": "4.3",
                "id_anchor": "sub-4-3",
                "judul": "Studi Kasus Kontekstual: Transaksi Kantin SMK Gorontalo",
                "penjelasan": (
                    "Gabungan perulangan dan percabangan sering dipakai pada aplikasi nyata, seperti menjumlahkan "
                    "harga beberapa porsi Binte Biluhuta lalu menerapkan diskon otomatis jika melewati batas minimal."
                ),
            },
        ],
        "poin": [
            "while cocok digunakan jika jumlah iterasi bergantung pada kondisi dinamis.",
            "Perintah break menghentikan perulangan secara paksa.",
            "Perintah continue melewati sisa iterasi saat ini dan lanjut ke iterasi berikutnya.",
        ],
        "kode": (
            "# Studi Kasus: Menghitung total pembelian Binte Biluhuta di kantin sekolah\n"
            "harga_porsi = 15000\n"
            "jumlah_porsi = 3\n"
            "total = 0\n\n"
            "for i in range(jumlah_porsi):\n"
            "    total += harga_porsi\n\n"
            "if total >= 40000:\n"
            "    total -= 5000  # Diskon pelajar Rp5.000\n"
            "print('Total bayar: Rp', total)"
        ),
        "output": "Total bayar: Rp 40000",
    },
]

SOAL_KUIS = [
    {
        "id": 1,
        "pertanyaan": "Apa output dari potongan kode Python berikut?",
        "kode": "x = 12\nif x > 15:\n    print('A')\nelif x > 10:\n    print('B')\nelse:\n    print('C')",
        "pilihan": {"A": "A", "B": "B", "C": "C", "D": "A dan B"},
        "jawaban": "B",
        "hint": "Periksa kondisi pertama (12 > 15 adalah False), lalu cek kondisi elif berikutnya.",
        "pembahasan": "Karena 12 > 15 bernilai False, program memeriksa elif 12 > 10 yang bernilai True sehingga mencetak 'B'.",
    },
    {
        "id": 2,
        "pertanyaan": "Operator mana yang digunakan di Python untuk membandingkan apakah dua nilai sama?",
        "kode": None,
        "pilihan": {"A": "=", "B": "==", "C": "!=", "D": "==="},
        "jawaban": "B",
        "hint": "Tanda '=' tunggal dipakai untuk mengisi variabel, bukan membandingkan.",
        "pembahasan": "Operator '==' digunakan untuk membandingkan kesamaan nilai di Python.",
    },
    {
        "id": 3,
        "pertanyaan": "Angka apa saja yang dihasilkan oleh fungsi range(1, 5) di Python?",
        "kode": None,
        "pilihan": {
            "A": "1, 2, 3, 4, 5",
            "B": "0, 1, 2, 3, 4",
            "C": "1, 2, 3, 4",
            "D": "2, 3, 4, 5",
        },
        "jawaban": "C",
        "hint": "Nilai batas akhir (stop) pada range(start, stop) tidak ikut disertakan.",
        "pembahasan": "range(1, 5) dimulai dari 1 dan berhenti sebelum 5, sehingga menghasilkan 1, 2, 3, 4.",
    },
    {
        "id": 4,
        "pertanyaan": "Berapa kali kata 'Gorontalo' dicetak oleh kode berikut?",
        "kode": "for i in range(4):\n    print('Gorontalo')",
        "pilihan": {"A": "3 kali", "B": "4 kali", "C": "5 kali", "D": "Tidak tercetak"},
        "jawaban": "B",
        "hint": "range(4) menghasilkan 0, 1, 2, 3. Hitung jumlah angkanya.",
        "pembahasan": "range(4) menghasilkan 4 elemen (0, 1, 2, 3), sehingga perulangan berjalan 4 kali.",
    },
    {
        "id": 5,
        "pertanyaan": "Apa hasil evaluasi ekspresi logika berikut?",
        "kode": "nilai = 80\nabsen = 70\nhasil = (nilai >= 75) and (absen >= 80)\nprint(hasil)",
        "pilihan": {"A": "True", "B": "False", "C": "80", "D": "Error"},
        "jawaban": "B",
        "hint": "Operator 'and' hanya bernilai True jika kedua sisi bernilai True.",
        "pembahasan": "nilai >= 75 bernilai True, tetapi absen >= 80 bernilai False. True and False menghasilkan False.",
    },
    {
        "id": 6,
        "pertanyaan": "Apa output dari perulangan while berikut?",
        "kode": "n = 1\nwhile n <= 3:\n    print(n, end=' ')\n    n += 1",
        "pilihan": {"A": "1 2 3", "B": "1 2", "C": "0 1 2 3", "D": "1 2 3 4"},
        "jawaban": "A",
        "hint": "Ikuti nilai n mulai dari 1, lalu bertambah 1 setiap iterasi hingga n > 3.",
        "pembahasan": "Loop berjalan saat n = 1, 2, dan 3. Saat n menjadi 4, kondisi n <= 3 bernilai False dan loop berhenti.",
    },
    {
        "id": 7,
        "pertanyaan": "Apa fungsi perintah 'break' di dalam sebuah perulangan?",
        "kode": None,
        "pilihan": {
            "A": "Melewati satu iterasi saja",
            "B": "Mengulang dari awal",
            "C": "Menghentikan seluruh perulangan segera",
            "D": "Menghapus variabel perulangan",
        },
        "jawaban": "C",
        "hint": "Bandingkan dengan 'continue' yang hanya melompati iterasi saat ini.",
        "pembahasan": "Perintah break langsung menghentikan perulangan dan keluar dari blok loop.",
    },
    {
        "id": 8,
        "pertanyaan": "Apa output dari kode berikut yang menggunakan range dengan step?",
        "kode": "total = 0\nfor x in range(2, 8, 2):\n    total += x\nprint(total)",
        "pilihan": {"A": "10", "B": "12", "C": "14", "D": "20"},
        "jawaban": "B",
        "hint": "range(2, 8, 2) menghasilkan 2, 4, dan 6. Jumlahkan ketiganya.",
        "pembahasan": "Nilai x berturut-turut adalah 2, 4, 6 (8 tidak termasuk). Total = 2 + 4 + 6 = 12.",
    },
    {
        "id": 9,
        "pertanyaan": "Apa yang terjadi jika variabel penghitung pada perulangan while lupa diperbarui?",
        "kode": "i = 1\nwhile i <= 5:\n    print(i)",
        "pilihan": {
            "A": "Program mencetak 1 sampai 5",
            "B": "Program langsung berhenti",
            "C": "Terjadi SyntaxError",
            "D": "Terjadi infinite loop (perulangan tanpa henti)",
        },
        "jawaban": "D",
        "hint": "Jika i selalu bernilai 1, apakah kondisi i <= 5 pernah menjadi False?",
        "pembahasan": "Karena i tetap 1, kondisi i <= 5 selalu True sehingga loop berjalan terus-menerus (infinite loop).",
    },
    {
        "id": 10,
        "pertanyaan": "Apa output dari kode berikut?",
        "kode": "for i in range(1, 6):\n    if i == 3:\n        continue\n    print(i, end=' ')",
        "pilihan": {
            "A": "1 2",
            "B": "1 2 4 5",
            "C": "1 2 3 4 5",
            "D": "3",
        },
        "jawaban": "B",
        "hint": "Perintah continue melompati baris print(i) khusus ketika i bernilai 3.",
        "pembahasan": "Saat i == 3, perintah continue melewati print(i) dan melanjutkan ke i = 4 dan 5. Output: 1 2 4 5.",
    },
]

REKOMENDASI_ADAPTIF = {
    "Rendah": {
        "level": "Rendah",
        "badge_class": "badge-low",
        "judul_strategi": "Mode Penguatan Dasar (Remedial Terbimbing)",
        "pesan_adaptif": (
            "Hasil prediksi AI menunjukkan Anda masih memerlukan penguatan pada konsep dasar "
            "percabangan dan perulangan. Jangan khawatir — pelajari penjelasan ulang dengan analogi "
            "sederhana di bawah ini, lalu coba latihan terbimbing sebelum mengulang kuis."
        ),
        "tujuan_belajar": [
            "Memahami alur keputusan if-elif-else dengan analogi kehidupan sehari-hari.",
            "Memahami cara kerja range(start, stop) dan pembaruan variabel di while.",
            "Menghindari kesalahan dasar seperti lupa titik dua (:) atau salah indentasi.",
        ],
        "materi_tambahan": [
            {
                "judul": "1. Analogi Sederhana Percabangan (Lampu Lalu Lintas)",
                "isi": (
                    "Bayangkan percabangan seperti lampu lalu lintas di perempatan Kota Gorontalo: "
                    "JIKA lampu hijau maka jalan, JIKA TIDAK maka cek apakah kuning (hati-hati), "
                    "SELAIN ITU berhenti. Program selalu mengecek dari atas ke bawah dan hanya menjalankan "
                    "SATU blok pertama yang kondisinya benar."
                ),
                "kode": (
                    "lampu = 'kuning'\n\n"
                    "if lampu == 'hijau':\n"
                    "    print('Silakan jalan')\n"
                    "elif lampu == 'kuning':\n"
                    "    print('Pelan-pelan / hati-hati')\n"
                    "else:\n"
                    "    print('Berhenti')"
                ),
            },
            {
                "judul": "2. Membaca range() Langkah demi Langkah",
                "isi": (
                    "Aturan paling mudah mengingat range(a, b): mulai dari angka a, lalu berhenti "
                    "SATU ANGKA SEBELUM b. Contoh: range(1, 4) menghasilkan 1, 2, 3 (angka 4 tidak ikut)."
                ),
                "kode": (
                    "# Mencetak angka 1, 2, 3\n"
                    "for angka in range(1, 4):\n"
                    "    print('Langkah ke-', angka)"
                ),
            },
        ],
        "latihan_interaktif": [
            {
                "pertanyaan": "Jika umur = 16, apa output dari: if umur >= 17: print('Boleh SIM') else: print('Belum boleh')?",
                "pilihan": ["Boleh SIM", "Belum boleh", "Error"],
                "jawaban_benar": "Belum boleh",
                "penjelasan": "Karena 16 >= 17 bernilai False, maka blok else yang dijalankan.",
            },
            {
                "pertanyaan": "Fungsi range(0, 3) menghasilkan angka apa saja?",
                "pilihan": ["0, 1, 2", "0, 1, 2, 3", "1, 2, 3"],
                "jawaban_benar": "0, 1, 2",
                "penjelasan": "Dimulai dari 0 dan berhenti sebelum 3, yaitu 0, 1, dan 2.",
            },
        ],
    },
    "Sedang": {
        "level": "Sedang",
        "badge_class": "badge-medium",
        "judul_strategi": "Mode Latihan Terarah & Pendalaman Kasus",
        "pesan_adaptif": (
            "Hasil prediksi AI menunjukkan pemahaman dasar Anda sudah cukup baik! "
            "Untuk naik ke level Tinggi, fokuslah pada ketelitian membaca alur logika (and/or), "
            "penggunaan break/continue, dan latihan studi kasus nyata."
        ),
        "tujuan_belajar": [
            "Menggabungkan percabangan di dalam perulangan secara tepat.",
            "Membedakan perilaku break dan continue saat menelusuri kode.",
            "Menyelesaikan studi kasus pemrograman sederhana tanpa bantuan hint.",
        ],
        "materi_tambahan": [
            {
                "judul": "1. Studi Kasus UMKM Gorontalo: Hitung Tarif Bentor & Diskon",
                "isi": (
                    "Perhatikan bagaimana percabangan digunakan untuk menentukan tarif berdasarkan jarak, "
                    "sedangkan perulangan digunakan untuk menghitung total beberapa perjalanan."
                ),
                "kode": (
                    "jarak_list = [2, 5, 8]\n"
                    "total_tarif = 0\n\n"
                    "for jarak in jarak_list:\n"
                    "    if jarak <= 3:\n"
                    "        tarif = 10000\n"
                    "    elif jarak <= 6:\n"
                    "        tarif = 15000\n"
                    "    else:\n"
                    "        tarif = 20000\n"
                    "    total_tarif += tarif\n\n"
                    "print('Total tarif 3 perjalanan: Rp', total_tarif)  # 10000 + 15000 + 20000 = 45000"
                ),
            },
            {
                "judul": "2. Tips Cepat Membedakan break vs continue",
                "isi": (
                    "Gunakan break jika ingin KELUAR TOTAL dari loop (misalnya data yang dicari sudah ketemu). "
                    "Gunakan continue jika hanya ingin MELEWATI satu data tertentu lalu lanjut ke data berikutnya."
                ),
                "kode": (
                    "# Hanya menjumlahkan nilai yang valid (>= 0)\n"
                    "data = [80, -1, 90, 75]\n"
                    "jumlah = 0\n"
                    "for n in data:\n"
                    "    if n < 0:\n"
                    "        continue\n"
                    "    jumlah += n\n"
                    "print(jumlah)  # Output: 245"
                ),
            },
        ],
        "latihan_interaktif": [
            {
                "pertanyaan": "Pada kode: for i in range(1, 6): if i == 4: break; print(i) — angka terakhir yang dicetak adalah?",
                "pilihan": ["3", "4", "5"],
                "jawaban_benar": "3",
                "penjelasan": "Saat i == 4, perintah break langsung menghentikan loop sebelum print(4) dijalankan.",
            },
            {
                "pertanyaan": "Jika nilai = 75 dan tugas_lengkap = False, apa hasil dari (nilai >= 75) or tugas_lengkap?",
                "pilihan": ["True", "False", "Error"],
                "jawaban_benar": "True",
                "penjelasan": "Operator 'or' bernilai True selama minimal satu kondisi bernilai True.",
            },
        ],
    },
    "Tinggi": {
        "level": "Tinggi",
        "badge_class": "badge-high",
        "judul_strategi": "Mode Pengayaan & Tantangan Lanjutan",
        "pesan_adaptif": (
            "Luar biasa! Hasil prediksi AI menunjukkan penguasaan Anda berada pada tingkat Tinggi. "
            "Anda siap mempelajari materi lanjutan berupa Nested Loop (perulangan bersarang) "
            "dan menyelesaikan tantangan mini-coding."
        ),
        "tujuan_belajar": [
            "Menerapkan perulangan bersarang (nested loop) untuk pola dan data 2 dimensi.",
            "Mengombinasikan struktur kontrol, list, dan fungsi untuk menyelesaikan masalah nyata.",
            "Menganalisis efisiensi dan keterbacaan kode Python.",
        ],
        "materi_tambahan": [
            {
                "judul": "1. Materi Lanjutan: Perulangan Bersarang (Nested Loop)",
                "isi": (
                    "Nested loop adalah perulangan di dalam perulangan. Setiap 1 kali iterasi loop luar, "
                    "loop dalam akan berjalan sampai selesai. Teknik ini penting untuk mengolah matriks, "
                    "tabel nilai siswa, atau membuat pola."
                ),
                "kode": (
                    "# Rekap nilai 2 kelas SMK di Gorontalo\n"
                    "kelas_nilai = {\n"
                    "    'X PPLG 1': [85, 90, 78],\n"
                    "    'X PPLG 2': [70, 88, 92],\n"
                    "}\n\n"
                    "for nama_kelas, daftar_nilai in kelas_nilai.items():\n"
                    "    lulus = 0\n"
                    "    for n in daftar_nilai:\n"
                    "        if n >= 75:\n"
                    "            lulus += 1\n"
                    "    print(f'{nama_kelas}: {lulus}/{len(daftar_nilai)} siswa lulus')"
                ),
            },
            {
                "judul": "2. Tantangan Mini-Project (Untuk Praktik Mandiri di Lab)",
                "isi": (
                    "Buatlah program Python 'Sistem Kasir Kantin SMK Gorontalo' yang menerima input menu "
                    "berulang menggunakan while hingga kasir mengetik 'selesai', menghitung subtotal, "
                    "memberi diskon 10% jika total >= Rp50.000, lalu menampilkan struk pembayaran."
                ),
                "kode": (
                    "# Kerangka Tantangan:\n"
                    "total = 0\n"
                    "while True:\n"
                    "    item = input('Nama menu (ketik selesai untuk bayar): ')\n"
                    "    if item.lower() == 'selesai':\n"
                    "        break\n"
                    "    harga = int(input('Harga (Rp): '))\n"
                    "    total += harga\n\n"
                    "diskon = int(total * 0.1) if total >= 50000 else 0\n"
                    "print(f'Total Akhir: Rp {total - diskon:,}')"
                ),
            },
        ],
        "latihan_interaktif": [
            {
                "pertanyaan": "Berapa total bintang '*' yang dicetak oleh: for i in range(3): for j in range(4): print('*')?",
                "pilihan": ["7", "12", "16"],
                "jawaban_benar": "12",
                "penjelasan": "Loop luar berjalan 3 kali dan untuk setiap iterasinya loop dalam berjalan 4 kali (3 x 4 = 12).",
            },
            {
                "pertanyaan": "Jika list nilai = [60, 80, 90, 70], berapa banyak elemen yang memenuhi (n >= 75 and n % 10 == 0)?",
                "pilihan": ["1", "2", "3"],
                "jawaban_benar": "2",
                "penjelasan": "Nilai yang memenuhi keduanya adalah 80 dan 90 (total 2 elemen).",
            },
        ],
    },
}
