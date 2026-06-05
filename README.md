# FAST Receipt Detection — Data Science

Bagian Data Science dari **FAST (Financial Analysis and Smart Tracker)**. Fokus pada persiapan, validasi, dan analisis dataset struk belanja untuk mendukung model deteksi OCR dan pencatatan keuangan otomatis.

---

## Tujuan 

- Mengekstrak teks dari gambar struk menggunakan OCR.
- Menghasilkan pseudo labels secara otomatis dari hasil OCR.
- Menyusun dan menggabungkan dataset struk belanja dari berbagai sumber.
- Melakukan data preparation awal untuk kebutuhan analisis dan pelatihan model.
- Wrangling dan cleaning data struk belanja.
- Audit kualitas data dan validasi dataset.
- Exploratory Data Analysis (EDA) dan visualisasi.
- Menyediakan dataset siap pakai untuk tim AI Engineer.
- Membangun dashboard interaktif dengan Streamlit.

---

## Struktur Proyek

```
├── dashboard.py
├── requirements.txt
├── data/
│   ├── raw/              # pseudo_labels.csv, pseudo_labels_2.csv
│   └── processed/        # struk_belanja_merged.csv
├── notebooks/
│   ├── 00_ocr_to_pseudo_labels.ipynb
│   ├── 01_struk_belanja_merged_cleaning.ipynb
│   └── 02_audit_validasi_eda_struk_belanja_merged.ipynb
├── outputs/              # CSV hasil audit + visualisasi PNG
└── docs/                 # Dokumentasi tambahan
```

---

## Dataset
Dataset awal berupa kumpulan gambar struk belanja yang digunakan pada tahap OCR dan pseudo labeling. Karena ukuran dataset gambar cukup besar, dataset gambar awal tidak disimpan langsung di repository ini.

Sumber dataset awal dicatat pada file berikut:

```text
data/raw/external_dataset_source.txt
```

File data utama yang digunakan dalam project ini:

```text
data/raw/pseudo_labels.csv
data/raw/pseudo_labels_2.csv
data/processed/struk_belanja_merged.csv
```

---

## Alur Kerja Notebook

| Notebook | Deskripsi |
|----------|-----------|
| `00` | OCR → pseudo labels |
| `01` | Cleaning & merge → `struk_belanja_merged.csv` |
| `02` | Audit, validasi, EDA, rekomendasi untuk AI Engineer |

---

## Kategori Audit Data

| Kategori | Keterangan |
|----------|------------|
| `accepted_indonesia_candidate` | Data siap pakai |
| `review_non_indonesia` | Perlu pengecekan asal negara |
| `review_ocr_too_short` | Teks OCR terlalu pendek |
| `review_duplicate` | Potensi duplikat |
| `review_mixed_signal` | Sinyal campuran |

**Status untuk AI Engineer:**
- `struk_belanja_merged.csv` → bisa digunakan
- `usable_for_detection` → prioritas utama
- `usable_for_detection_need_image_check` → bisa digunakan, cek visual dulu
- `check_duplicate_before_use` → cek sebelum split agar tidak data leakage

---

## Dashboard Streamlit

Dashboard interaktif Streamlit untuk menampilkan ringkasan dataset, distribusi audit category, status penggunaan data untuk AI Engineer, EDA OCR, top keyword OCR, data explorer, dan preview category taxonomy.

**Link Dashboard Streamlit: https://fastworks-dashboard-fst-data-science.streamlit.app/**

```bash
cd FAST_receipt_detection_v1
pip install -r requirements.txt
python -m streamlit run dashboard.py
```

---

## Output Utama

```
outputs/dataset_audit_for_ai_engineer.csv  
outputs/dataset_audit_detail.csv
outputs/audit_category_summary.csv
outputs/ai_usage_summary.csv
outputs/eda_ocr_text_length_distribution.png
outputs/eda_top_ocr_keywords.png
```

---

## Tech Stack

Python · Pandas · Matplotlib · Plotly · Streamlit · Google Colab

---

## Author

**Data Science Cohort:**
Dytin Ba Devia Azzahro · Nalitha Eka Naswadyna
