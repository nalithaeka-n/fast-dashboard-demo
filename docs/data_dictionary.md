
# Data Dictionary

Dokumen ini menjelaskan arti setiap kolom pada file audit dataset struk belanja.

## File Utama

File yang digunakan:

`dataset_audit_for_ai_engineer.csv`

File ini merupakan hasil audit awal dari dataset `struk_belanja_merged.csv` yang telah diparsing dari hasil OCR.

## Daftar Kolom

| Kolom | Deskripsi |
|---|---|
| filename | Nama file gambar struk. |
| class | ID class dari dataset awal. |
| class_name | Nama class. Pada dataset ini class utama adalah `struk_belanja`. |
| bbox | Koordinat bounding box area struk belanja. |
| label | Teks hasil OCR otomatis dari area struk belanja. |
| source_file | Nama sumber file CSV yang digunakan. |
| non_indonesia_signal | Kata kunci yang mengindikasikan struk kemungkinan berasal dari luar Indonesia. |
| indonesia_signal | Kata kunci yang mengindikasikan struk kemungkinan berasal dari Indonesia. |
| is_non_indonesia_candidate | Bernilai True jika ditemukan sinyal non Indonesia pada hasil OCR. |
| is_indonesia_candidate | Bernilai True jika ditemukan sinyal Indonesia pada hasil OCR. |
| ocr_text_length | Jumlah karakter pada teks OCR. |
| is_ocr_too_short | Bernilai True jika teks OCR terlalu pendek untuk dianalisis secara informatif. |
| is_duplicate_filename | Bernilai True jika filename muncul lebih dari satu kali. |
| review_status | Status audit awal, seperti `accepted_candidate` atau `review`. |
| audit_reason | Alasan mengapa data masuk ke status tertentu. |
| audit_category | Kategori audit yang lebih detail, seperti `review_non_indonesia`, `review_unknown_country`, atau `accepted_indonesia_candidate`. |
| ai_usage_status | Rekomendasi penggunaan data untuk kebutuhan AI Engineer. |
| ai_usage_notes | Catatan tambahan terkait penggunaan data. |

## Catatan Penting

Kolom `label` merupakan hasil OCR otomatis, bukan ground truth manual. Oleh karena itu, kolom ini belum dapat digunakan sebagai acuan final untuk evaluasi akurasi ekstraksi teks.

Untuk kebutuhan model deteksi struk belanja, data non Indonesia tidak otomatis dibuang karena tim AI Engineer menyetujui penggunaannya selama gambar tersebut tetap berupa struk belanja.

Data dengan status `check_duplicate_before_use` perlu dicek sebelum proses split dataset agar tidak terjadi data leakage antara train, validation, dan test.

Data dengan status `usable_for_detection_need_image_check` masih dapat digunakan untuk deteksi struk, tetapi sebaiknya dicek melalui gambar karena hasil OCR terlalu pendek.
