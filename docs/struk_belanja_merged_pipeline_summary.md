
# struk_belanja_merged Pipeline Summary

## Overview

Dokumen ini menjelaskan ringkasan pipeline pembentukan file `struk_belanja_merged.csv`.

File `struk_belanja_merged.csv` merupakan hasil parsing dari proses OCR pada gambar struk belanja. File ini digunakan sebagai input awal untuk proses audit, validasi, EDA, dan handoff ke tim AI Engineer.

## Purpose

Tujuan utama dari file ini adalah menyediakan data hasil ekstraksi OCR dari area struk belanja dengan satu class utama, yaitu `struk_belanja`.

Dataset ini mendukung kebutuhan awal AI Engineer untuk memahami struktur data, mengecek hasil OCR, dan menyiapkan eksperimen model deteksi struk belanja.

## Input

Input utama dalam proses ini adalah:

1. Gambar struk belanja
2. Bounding box area `struk_belanja`
3. Hasil OCR dari area struk belanja

## Main Process

Secara umum, proses pembentukan CSV dilakukan melalui beberapa tahap:

1. Membaca data gambar struk belanja
2. Mengambil area struk berdasarkan bounding box
3. Menjalankan OCR pada area struk
4. Menyimpan hasil OCR ke dalam bentuk tabel
5. Menggabungkan hasil parsing menjadi satu file CSV akhir

## Output

Output utama dari proses ini adalah:

`struk_belanja_merged.csv`

File tersebut memiliki kolom utama:

| Kolom | Deskripsi |
|---|---|
| filename | Nama file gambar struk. |
| class | ID class dari dataset awal. |
| class_name | Nama class. Pada dataset ini class utama adalah `struk_belanja`. |
| bbox | Koordinat bounding box area struk belanja. |
| label | Teks hasil OCR otomatis dari area struk belanja. |

## Relation with Audit Notebook

Setelah file `struk_belanja_merged.csv` terbentuk, file tersebut digunakan dalam notebook audit untuk melakukan:

1. Validasi struktur dataset
2. Pengecekan missing value
3. Pengecekan duplicate filename
4. Audit indikasi struk Indonesia dan non Indonesia
5. Evaluasi panjang teks OCR
6. Analisis top keyword OCR
7. Penyusunan rekomendasi penggunaan untuk AI Engineer

## Important Notes

1. Kolom `label` berisi hasil OCR otomatis.
2. Hasil OCR belum dapat dianggap sebagai ground truth manual.
3. Data non Indonesia tidak otomatis dibuang karena tim AI Engineer menyetujui penggunaannya untuk kebutuhan deteksi bentuk struk.
4. Data dengan OCR terlalu pendek perlu dicek secara visual jika ingin digunakan untuk evaluasi kualitas teks.
5. Duplicate filename perlu dicek sebelum proses split dataset agar tidak terjadi data leakage.

## Related Files

Dokumen dan output yang berkaitan:

1. `dataset_audit_initial.csv`
2. `dataset_audit_detail.csv`
3. `dataset_audit_for_ai_engineer.csv`
4. `data_dictionary.md`
5. `category_taxonomy.md`
