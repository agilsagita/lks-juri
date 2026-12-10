# Penilaian Juri — LKS SMK Web Technologies (Rental Alat Outdoor)

Aplikasi web satu halaman untuk juri menilai 11 peserta langsung dari HP. Tanpa login, tanpa server, data tersimpan di browser HP masing-masing.

**Buka:** https://agilsagita.github.io/lks-juri/

## Alur singkat

1. **Atur** → isi nama juri (mis. "Juri 2 — Agil"), cek jumlah peserta (default 11), pilih skala.
2. **Nilai** → pilih peserta di strip atas, isi skor per indikator.
   - Chip 70–100 = satu ketukan (paling cepat).
   - Tombol − / + = koreksi 5 poin.
   - Kotak angka = ketik langsung.
   - "Salin skor dari peserta sebelumnya" untuk mempercepat.
3. **Rekap** → peringkat, penanda peserta belum lengkap, ekspor.

## Skala nilai

File Excel panitia berbobot 40/30/10/**20** (D-02 = 8% + D-01 6% + D-03 6%), sehingga total maksimal 100 padahal judul tertulis 90. Aplikasi menyediakan dua pilihan di tab **Atur**:

- **Ikuti Excel (maks 100)** — persis rumus file panitia.
- **Normal (maks 90)** — D diskalakan ke 10% sesuai judul.

Kedua juri wajib memakai pilihan yang sama.

## Gabung dua juri

1. Juri A menekan **Unduh file juri (.json)** di tab Rekap.
2. Kirim file itu (WhatsApp/Telegram) ke HP juri B.
3. Juri B: **Rekap → Impor file juri lain**.
4. Rata-rata hanya dihitung bila kedua juri sudah mengisi 20 indikator peserta tersebut. Kolom Δ menandai selisih ≥10 poin (perlu dibahas berdua).
5. **Salin rekap gabungan** → tempel ke Excel.

## Ekspor ke Excel panitia

- **Salin matriks skor** → tempel di sel (Ctrl+V) → 23 kolom rapi (Kode, Nama, Sekolah, 20 skor, Total).
- **Unduh matriks .csv** → pemisah `;`, langsung terbaca Excel Indonesia.
- Skor yang ditempel ke sheet *Input Nilai 11 Peserta* otomatis mengisi Rekap Peringkat.

## Catatan teknis

- Data di `localStorage` HP. Jangan pakai mode Incognito/Private.
- Service worker menyimpan halaman: setelah dibuka sekali, tetap jalan meski wifi venue putus.
- Unduh `.json` sebagai cadangan tiap selesai 3–4 peserta.
- Satu HP = satu juri. Dua juri di satu HP: pakai dua browser berbeda.
