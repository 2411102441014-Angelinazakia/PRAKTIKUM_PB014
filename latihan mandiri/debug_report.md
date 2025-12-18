# Laporan Penelusuran Bug (Debug Report)
**Kasus:** Bug PPN 10% pada Diskon Calculator

## 1. Gejala Masalah (Symptoms)
Saat menjalankan unit test pada `test_diskon_advanced.py`, ditemukan kegagalan (FAIL) pada pengujian nilai float.
- **Input:** Harga 999, Diskon 33%.
- **Harapan:** 669.33.
- **Hasil Aktual:** 736.26.

## 2. Langkah Debugging (pdb)
Saya menggunakan modul `pdb` untuk melacak nilai variabel secara runtime pada file `diskon_service.py`.

**Langkah yang dilakukan:**
1. [cite_start]Menyisipkan `pdb.set_trace()` sebelum baris return di fungsi `hitung_diskon`
2. Menjalankan program di terminal.
3. [cite_start]Menggunakan perintah `p` (print) untuk memeriksa variabel
   - `(Pdb) p harga_akhir` (sebelum baris bug) -> Output: `669.33`
   - [cite_start]Melakukan langkah berikutnya dengan perintah `n` 
   - `(Pdb) p harga_akhir` (setelah baris bug) -> Output: `736.2629...`

## 3. Identifikasi Akar Masalah (Root Cause)
Ditemukan bahwa nilai `harga_akhir` bertambah secara tidak sengaja karena adanya operasi aritmatika tambahan:
[cite_start]`harga_akhir = harga_akhir + (harga_akhir * 0.1)`[cite: 186].
Baris ini secara salah menambahkan PPN 10% ke harga yang seharusnya sudah final.

## 4. Solusi
Menghapus atau memberikan komentar pada baris perhitungan PPN 10% agar fungsi hanya mengembalikan harga setelah diskon murni.