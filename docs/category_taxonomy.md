
# Category Taxonomy

## Overview

Dokumen ini berisi rancangan awal kategori pengeluaran untuk project FAST. Kategori ini disusun sebagai acuan bagi tim AI Engineer ketika melakukan proses item extraction dan automatic categorization dari hasil OCR struk belanja.

Dokumen ini bukan hasil training model dan bukan hasil klasifikasi final. Taxonomy ini digunakan sebagai panduan awal agar output kategori dari AI atau LLM lebih konsisten.

## Main Categories

| Kategori | Deskripsi | Contoh Item |
|---|---|---|
| F&B | Pengeluaran untuk makanan dan minuman. | nasi, ayam, kopi, teh, roti, snack, mie, restoran |
| Groceries | Kebutuhan belanja harian atau bahan makanan. | beras, telur, minyak, susu, gula, sayur, buah |
| Kesehatan | Produk kesehatan, obat, dan kebutuhan medis ringan. | obat, vitamin, masker, antiseptik, paracetamol |
| Rumah Tangga | Kebutuhan rumah tangga dan kebersihan. | sabun, deterjen, tisu, pewangi, cairan pembersih |
| Kecantikan dan Perawatan Diri | Produk perawatan tubuh, skincare, dan kosmetik. | shampoo, sabun wajah, skincare, lotion, kosmetik |
| Transportasi | Pengeluaran terkait perjalanan dan mobilitas. | bensin, parkir, tol, tiket, transport |
| Pendidikan dan ATK | Buku, alat tulis, atau kebutuhan belajar. | buku, pulpen, kertas, binder, alat tulis |
| Elektronik dan Aksesoris | Produk elektronik kecil dan aksesoris. | kabel, charger, baterai, headset |
| Fashion | Pakaian dan aksesoris fashion. | baju, celana, sepatu, tas, kaos kaki |
| Hiburan dan Lifestyle | Pengeluaran rekreasi atau gaya hidup. | bioskop, game, mainan, voucher, membership |
| Tagihan dan Layanan | Pembayaran layanan atau tagihan. | pulsa, paket data, listrik, air, subscription |
| Lainnya | Item yang tidak dapat dimasukkan secara jelas ke kategori utama. | item tidak terbaca, item umum, miscellaneous |

## Categorization Rules

1. Jika item berupa makanan atau minuman siap konsumsi, masukkan ke kategori `F&B`.
2. Jika item berupa bahan makanan atau kebutuhan dapur, masukkan ke kategori `Groceries`.
3. Jika item berkaitan dengan obat, vitamin, atau kebutuhan kesehatan, masukkan ke kategori `Kesehatan`.
4. Jika item berkaitan dengan kebersihan rumah atau perlengkapan rumah, masukkan ke kategori `Rumah Tangga`.
5. Jika item berkaitan dengan perawatan tubuh, skincare, atau kosmetik, masukkan ke kategori `Kecantikan dan Perawatan Diri`.
6. Jika item berkaitan dengan bensin, parkir, tol, tiket, atau perjalanan, masukkan ke kategori `Transportasi`.
7. Jika item berkaitan dengan buku, alat tulis, atau kebutuhan belajar, masukkan ke kategori `Pendidikan dan ATK`.
8. Jika item tidak jelas atau hasil OCR tidak terbaca, masukkan sementara ke kategori `Lainnya`.

## Special Cases

### Minuman dari minimarket

Jika item seperti kopi, susu, teh, atau minuman kemasan dibeli di minimarket, tetap kategorikan sebagai `F&B`.

### Bahan makanan

Jika item seperti beras, telur, minyak, dan gula dibeli di supermarket, kategorikan sebagai `Groceries`, bukan `F&B`.

### Produk kesehatan di minimarket

Jika item seperti vitamin, obat batuk, masker, atau antiseptik dibeli di minimarket, kategorikan sebagai `Kesehatan`.

### Produk perawatan diri

Jika item seperti shampoo, sabun wajah, lotion, deodorant, atau skincare muncul pada struk, kategorikan sebagai `Kecantikan dan Perawatan Diri`.

### Item tidak terbaca

Jika nama item tidak dapat dipahami dari hasil OCR, gunakan kategori `Lainnya` dan beri catatan bahwa item membutuhkan review manual.

## Recommended JSON Output

Taxonomy ini dapat digunakan untuk membantu AI Engineer menghasilkan output seperti berikut:

{
  "item_name": "Kopi Susu Gula Aren",
  "quantity": 1,
  "price": 18000,
  "category": "F&B"
}

## Notes for AI Engineer

1. Kategori ini masih dapat disesuaikan dengan kebutuhan produk.
2. Jika item memiliki konteks ambigu, gunakan kategori yang paling dekat berdasarkan fungsi utama item.
3. Jika confidence rendah, gunakan kategori `Lainnya` dan beri flag untuk review.
4. Taxonomy ini sebaiknya digunakan sebagai constraint pada prompt LLM agar kategori output lebih konsisten.
