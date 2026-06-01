\# Business Questions

Dokumen ini berisi pertanyaan bisnis yang digunakan untuk mengarahkan proses analisis data pada project FAST.

\#\# Main Business Question

Bagaimana dataset struk belanja dapat disiapkan agar cukup layak digunakan untuk mendukung sistem deteksi struk dan pengelolaan pengeluaran otomatis?

\#\# Supporting Questions

\#\#\# 1\. Apakah struktur dataset sudah sesuai untuk kebutuhan model?

Pertanyaan ini dijawab dengan mengecek jumlah data, nama kolom, missing value, distribusi class, duplicate filename, dan format bounding box.

Output terkait:

\`02\_audit\_validasi\_eda\_struk\_belanja\_merged.ipynb\`    
\`data\_dictionary.md\`

\#\#\# 2\. Berapa banyak data yang dapat digunakan untuk kebutuhan model deteksi struk?

Pertanyaan ini dijawab dengan membuat status penggunaan data untuk AI Engineer, seperti \`usable\_for\_detection\`, \`usable\_for\_detection\_need\_image\_check\`, dan \`check\_duplicate\_before\_use\`.

Output terkait:

\`dataset\_audit\_for\_ai\_engineer.csv\`    
\`audit\_category\_summary.csv\`    
\`ai\_usage\_summary.csv\`

\#\#\# 3\. Apakah terdapat data yang perlu dicek sebelum digunakan?

Pertanyaan ini dijawab dengan mengidentifikasi duplicate filename, OCR terlalu pendek, dan data yang membutuhkan image check.

Output terkait:

\`dataset\_audit\_detail.csv\`    
\`dataset\_audit\_for\_ai\_engineer.csv\`

\#\#\# 4\. Bagaimana karakteristik hasil OCR pada dataset?

Pertanyaan ini dijawab dengan menganalisis panjang teks OCR, jumlah kata OCR, serta data dengan OCR terlalu pendek.

Output terkait:

\`02\_audit\_validasi\_eda\_struk\_belanja\_merged.ipynb\`    
\`eda\_ocr\_text\_length\_distribution.png\`    
\`ocr\_eda\_summary.csv\`

\#\#\# 5\. Kata apa yang paling sering muncul pada hasil OCR?

Pertanyaan ini dijawab dengan melakukan analisis top keyword dari hasil OCR untuk memahami pola umum teks struk.

Output terkait:

\`eda\_top\_ocr\_keywords.csv\`    
\`eda\_top\_ocr\_keywords.png\`

\#\#\# 6\. Apakah data non Indonesia perlu dikeluarkan?

Untuk kebutuhan model deteksi bentuk struk, data non Indonesia tidak otomatis dikeluarkan karena tim AI Engineer tetap dapat menggunakannya selama gambar tersebut merepresentasikan struk belanja.

Output terkait:

\`dataset\_audit\_detail.csv\`    
\`dataset\_audit\_for\_ai\_engineer.csv\`

\#\#\# 7\. Bagaimana kategori pengeluaran dapat disusun untuk tahap lanjutan?

Pertanyaan ini dijawab dengan membuat category taxonomy sebagai acuan awal untuk proses item extraction dan automatic categorization oleh AI Engineer.

Output terkait:

\`category\_taxonomy.md\`  
