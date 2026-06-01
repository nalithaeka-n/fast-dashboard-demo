\# Data Science Requirement Mapping

Dokumen ini memetakan pekerjaan Data Science dalam project FAST terhadap kewajiban yang harus dipenuhi oleh tim Data Science.

| No | Kewajiban Data Science | Implementasi dalam Project FAST | Output |  
|---|---|---|---|  
| 1 | Mengumpulkan dan menganalisis permasalahan, kemudian menentukan satu solusi utama | Masalah utama yang diangkat adalah kesulitan pengguna mencatat pengeluaran manual dari struk belanja. Solusi yang dikembangkan adalah sistem otomatis berbasis OCR dan AI untuk mendeteksi struk, mengekstrak informasi pengeluaran, dan mendukung pengelolaan keuangan otomatis. | README.md, business\_questions.md |  
| 2 | Data wrangling end to end | Data dikumpulkan dari dataset struk, diproses menjadi \`pseudo\_labels.csv\`, difilter menjadi class \`struk\_belanja\`, lalu digabung dengan data tambahan menjadi \`struk\_belanja\_merged.csv\`. Dataset kemudian divalidasi, diaudit, dan disiapkan untuk AI Engineer. | 00\_devia\_ocr\_to\_pseudo\_labels.ipynb, 01\_devia\_merge\_struk\_belanja.ipynb, struk\_belanja\_merged\_pipeline\_summary.md |  
| 3 | Mendefinisikan pertanyaan bisnis yang dapat diukur | Pertanyaan bisnis disusun untuk mengukur kelayakan data struk, kualitas OCR, kesiapan dataset untuk model deteksi, serta kebutuhan pengecekan data sebelum digunakan. | business\_questions.md |  
| 4 | Melakukan EDA | EDA dilakukan pada struktur dataset, missing value, duplicate filename, distribusi class, panjang teks OCR, jumlah kata OCR, dan top keyword OCR. | 02\_audit\_validasi\_eda\_struk\_belanja\_merged.ipynb |  
| 5 | Visualisasi dan explanatory analysis | Visualisasi dibuat untuk distribusi panjang teks OCR dan top keyword OCR. Hasilnya digunakan untuk menjelaskan kualitas dataset dan karakteristik OCR. | eda\_ocr\_text\_length\_distribution.png, eda\_top\_ocr\_keywords.png |  
| 6 | Dashboard interaktif Streamlit | Dashboard interaktif dibuat untuk menampilkan ringkasan dataset, distribusi audit category, status penggunaan data untuk AI Engineer, EDA panjang OCR, top keyword OCR, data explorer, serta preview category taxonomy. | dashboard.py |  
| 7 | Memastikan data siap diproses model dan membuat data dictionary | Dataset divalidasi, diberi status penggunaan untuk AI Engineer, serta dilengkapi data dictionary agar struktur data mudah dipahami. | dataset\_audit\_for\_ai\_engineer.csv, data\_dictionary.md |

