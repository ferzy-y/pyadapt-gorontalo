"""
Skrip Pembangunan Dataset Simulasi & Pelatihan Model Prediksi (Tugas 4)
Proyek Akhir: Prototipe Sistem Pembelajaran Adaptif Berbasis Kecerdasan Buatan
Topik: Dasar Pemrograman Python (Percabangan & Perulangan)
Konteks: Satuan Pendidikan SMK/SMA di Provinsi Gorontalo
"""

import json
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "dataset_siswa.csv")
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODELS_DIR, "model_adaptif.pkl")
EVAL_PATH = os.path.join(MODELS_DIR, "evaluasi_model.json")

FEATURE_COLUMNS = [
    "skor_kuis",
    "waktu_pengerjaan",
    "jumlah_hint",
    "waktu_baca_materi",
]
CLASS_LABELS = ["Rendah", "Sedang", "Tinggi"]


def generate_realistic_dataset(n_samples: int = 300, seed: int = 42) -> pd.DataFrame:
    """
    Menghasilkan dataset simulasi realistis untuk 300 siswa SMK/SMA di Provinsi Gorontalo.
    Distribusi kelas seimbang (~100 per kelas) dengan variasi & overlap alami
    (termasuk pola siswa yang terburu-buru mengerjakan kuis namun nilainya rendah).
    """
    rng = np.random.default_rng(seed)
    rows = []

    n_per_class = n_samples // 3
    kelas_list = (
        ["Rendah"] * n_per_class
        + ["Sedang"] * n_per_class
        + ["Tinggi"] * (n_samples - 2 * n_per_class)
    )
    rng.shuffle(kelas_list)

    for idx, label in enumerate(kelas_list, start=1):
        if label == "Rendah":
            # Skor kuis umumnya 0-50 (kelipatan 10 sesuai 10 soal), sesekali 60
            skor = int(rng.choice([10, 20, 30, 40, 50, 60], p=[0.10, 0.22, 0.28, 0.22, 0.13, 0.05]))
            # Dua pola realistis: kesulitan (waktu lama) atau asal jawab (waktu terlalu cepat)
            if rng.random() < 0.25:
                waktu_kuis = int(np.clip(rng.normal(95, 25), 40, 150))
            else:
                waktu_kuis = int(np.clip(rng.normal(380, 75), 220, 600))
            jumlah_hint = int(rng.choice([2, 3, 4, 5], p=[0.15, 0.30, 0.35, 0.20]))
            waktu_baca = int(np.clip(rng.normal(95, 45), 25, 260))

        elif label == "Sedang":
            # Skor kuis umumnya 50-80
            skor = int(rng.choice([50, 60, 70, 80], p=[0.15, 0.35, 0.35, 0.15]))
            waktu_kuis = int(np.clip(rng.normal(255, 55), 130, 420))
            jumlah_hint = int(rng.choice([1, 2, 3], p=[0.30, 0.45, 0.25]))
            waktu_baca = int(np.clip(rng.normal(185, 50), 80, 340))

        else:  # Tinggi
            # Skor kuis umumnya 80-100, sesekali 70 dengan waktu sangat cepat & tanpa hint
            skor = int(rng.choice([70, 80, 90, 100], p=[0.05, 0.25, 0.40, 0.30]))
            waktu_kuis = int(np.clip(rng.normal(155, 40), 70, 270))
            jumlah_hint = int(rng.choice([0, 1, 2], p=[0.60, 0.32, 0.08]))
            waktu_baca = int(np.clip(rng.normal(230, 55), 110, 420))

        rows.append(
            {
                "id_siswa": f"S{idx:03d}",
                "skor_kuis": skor,
                "waktu_pengerjaan": waktu_kuis,
                "jumlah_hint": jumlah_hint,
                "waktu_baca_materi": waktu_baca,
                "tingkat_kemampuan": label,
            }
        )

    df = pd.DataFrame(rows)
    df.to_csv(DATASET_PATH, index=False)
    return df


def train_and_evaluate(df: pd.DataFrame) -> dict:
    """
    Melatih dan membandingkan 3 model klasifikasi (Random Forest, Decision Tree, Naive Bayes),
    lalu menyimpan model Random Forest sebagai model utama aplikasi Flask.
    """
    X = df[FEATURE_COLUMNS]
    y = df["tingkat_kemampuan"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    candidates = {
        "Random Forest": RandomForestClassifier(
            n_estimators=120,
            max_depth=8,
            min_samples_split=4,
            random_state=42,
        ),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=6,
            min_samples_split=5,
            random_state=42,
        ),
        "Gaussian Naive Bayes": GaussianNB(),
    }

    comparison = []
    trained_models = {}

    for name, clf in candidates.items():
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)

        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average="macro", zero_division=0)
        rec = recall_score(y_test, y_pred, average="macro", zero_division=0)
        f1 = f1_score(y_test, y_pred, average="macro", zero_division=0)
        cm = confusion_matrix(y_test, y_pred, labels=CLASS_LABELS)

        comparison.append(
            {
                "nama_model": name,
                "accuracy": round(acc * 100, 2),
                "precision": round(prec * 100, 2),
                "recall": round(rec * 100, 2),
                "f1_score": round(f1 * 100, 2),
                "confusion_matrix": cm.tolist(),
            }
        )
        trained_models[name] = clf

    # Model utama yang diintegrasikan: Random Forest
    primary_name = "Random Forest"
    primary_model = trained_models[primary_name]
    y_pred_primary = primary_model.predict(X_test)

    feature_importances = [
        {
            "fitur": feat,
            "bobot": round(float(imp) * 100, 2),
        }
        for feat, imp in zip(FEATURE_COLUMNS, primary_model.feature_importances_)
    ]
    feature_importances.sort(key=lambda x: x["bobot"], reverse=True)

    os.makedirs(MODELS_DIR, exist_ok=True)
    joblib.dump(primary_model, MODEL_PATH)

    primary_metrics = next(m for m in comparison if m["nama_model"] == primary_name)

    evaluation_summary = {
        "model_utama": primary_name,
        "jumlah_data_total": int(len(df)),
        "jumlah_data_latih": int(len(X_train)),
        "jumlah_data_uji": int(len(X_test)),
        "fitur": FEATURE_COLUMNS,
        "kelas": CLASS_LABELS,
        "distribusi_kelas": {
            k: int(v) for k, v in df["tingkat_kemampuan"].value_counts().items()
        },
        "metrik_utama": primary_metrics,
        "perbandingan_model": comparison,
        "feature_importance": feature_importances,
        "classification_report": classification_report(
            y_test, y_pred_primary, labels=CLASS_LABELS, zero_division=0
        ),
    }

    with open(EVAL_PATH, "w", encoding="utf-8") as f:
        json.dump(evaluation_summary, f, indent=2, ensure_ascii=False)

    return evaluation_summary


if __name__ == "__main__":
    print("=== 1. Membuat Dataset Simulasi Realistis (300 Siswa) ===")
    df_siswa = generate_realistic_dataset(n_samples=300, seed=42)
    print(f"Dataset tersimpan di: {DATASET_PATH}")
    print(df_siswa.head(5).to_string(index=False))
    print("\nDistribusi kelas:")
    print(df_siswa["tingkat_kemampuan"].value_counts().to_string())

    print("\n=== 2. Melatih & Mengevaluasi Model Prediksi (Tugas 4) ===")
    summary = train_and_evaluate(df_siswa)

    print("\nPerbandingan Model:")
    for item in summary["perbandingan_model"]:
        print(
            f"- {item['nama_model']:<22} | "
            f"Accuracy: {item['accuracy']:>6.2f}% | "
            f"F1-Score: {item['f1_score']:>6.2f}%"
        )

    print(f"\nModel utama ({summary['model_utama']}) tersimpan di: {MODEL_PATH}")
    print(f"Ringkasan evaluasi tersimpan di: {EVAL_PATH}")
    print("\nClassification Report (Random Forest):")
    print(summary["classification_report"])
