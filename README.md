# HeartGuard ❤️ — Aplikasi Data Mining Heart Failure

Aplikasi Streamlit untuk **Project Akhir Praktikum Data Mining 2026**.  
Melakukan klasifikasi risiko kematian pasien gagal jantung (DEATH_EVENT) menggunakan beberapa algoritma machine learning dengan tampilan premium.

## Fitur Utama

- **Upload Dataset CSV** — Gunakan dataset sendiri atau pakai dataset default bawaan
- **Ringkasan Data** — Preview, info kolom, missing value, statistik deskriptif
- **Status Kriteria Sangat Baik** — Cek otomatis: ≥5.000 baris, train ≥80%, test ≥85%
- **Visualisasi Eksploratif** — Pie chart, heatmap korelasi, histogram+violin, boxplot, scatter + LOWESS, bar chart kategorikal
- **5 Algoritma ML** — Logistic Regression, Naive Bayes, SVM, K-NN, Decision Tree
- **Auto-select model terbaik** — Bandingkan semua algoritma sekaligus
- **5-Fold Cross Validation** — Evaluasi lebih robust
- **Feature Importance** — Gini/koefisien/permutation importance (otomatis sesuai model)
- **Evaluasi Lengkap** — Confusion matrix, classification report, ROC Curve + AUC
- **Prediksi Pasien Baru** — Form interaktif dengan output probabilitas
- **Download CSV** — Export hasil prediksi data test

## Cara Menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

Pastikan file `heart_failure_clinical_records.csv` berada **satu folder** dengan `app.py`, atau upload dataset lewat sidebar aplikasi.

## Dataset

- **Nama**: Heart Failure Clinical Records Dataset  
- **Jumlah baris**: 5.001  
- **Kolom target**: `DEATH_EVENT` (0 = Selamat, 1 = Meninggal)  
- **Fitur**: age, anaemia, creatinine_phosphokinase, diabetes, ejection_fraction, high_blood_pressure, platelets, serum_creatinine, serum_sodium, sex, smoking, time

## Kriteria Penilaian yang Dipenuhi

| Kriteria | Status |
|---|---|
| Minimal 5.000 baris data | ✅ 5.001 baris |
| Akurasi Train ≥ 80% | ✅ Ditampilkan di dashboard |
| Akurasi Test ≥ 85% | ✅ Ditampilkan di dashboard |
| Upload dataset (.csv) | ✅ |
| Visualisasi hasil | ✅ |
| Implementasi Python & Streamlit | ✅ |
