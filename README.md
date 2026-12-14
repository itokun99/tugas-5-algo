# Tugas 5 — Audit Debugging dan Tracing

Program ini menghitung biaya fotokopi dengan tarif Rp500 per halaman. Program menampilkan biaya setiap permintaan dan total seluruh biaya. Jika daftar kosong atau ada jumlah halaman yang bukan bilangan bulat positif, program menampilkan pesan tanpa menghitung total.

## Cara menjalankan

```sh
python3 main.py   # Kode awal; berhenti dengan ZeroDivisionError
python3 fix.py    # Kode perbaikan; menjalankan enam kasus uji
```

## Penyebab kesalahan dan penelusuran nilai

Kode awal tidak memiliki kesalahan sintaks. Untuk data `[10, 20, 15]`, `range(len(daftar_halaman) - 1)` hanya memproses indeks `0` dan `1`, sehingga data 15 halaman terlewat. Rumus biayanya juga menambahkan 500, bukan mengalikan jumlah halaman dengan 500. Akibatnya, nilai `total` berubah dari `0` → `510` → `1030`. Setelah itu, program berhenti saat mencoba menghitung rata-rata untuk daftar kosong `[]` karena pembaginya nol.

Kode perbaikan memeriksa seluruh daftar sebelum mencetak biaya. Jika datanya valid, setiap permintaan diproses dan jumlah halamannya dikalikan 500. Untuk data yang sama, nilai `total` berubah dari `0` → `5000` → `15000` → `22500`.

## Hasil pengujian

| Masukan | Kode awal (`main.py`) | Kode perbaikan (`fix.py`) |
| --- | --- | --- |
| `[10, 20, 15]` | Biaya Rp510 dan Rp520; total Rp1.030 | Biaya Rp5.000, Rp10.000, dan Rp7.500; total Rp22.500 |
| `[10]` | Tidak mencetak biaya; fungsi mengembalikan `0` | Biaya dan total Rp5.000 |
| `[]` | Fungsi mengembalikan `0`; perhitungan rata-rata memicu `ZeroDivisionError` | Menampilkan pesan bahwa daftar kosong; total tidak dihitung |
| `[10, 0, 15]` | Biaya Rp510 dan Rp500; total Rp1.010 | Menolak `0`; tidak mencetak biaya maupun total |
| `[10, -5, 15]` | Biaya Rp510 dan Rp495; total Rp1.005 | Menolak `-5`; tidak mencetak biaya maupun total |
| `[10, "20", 15]` | Mencetak biaya Rp510, lalu berhenti dengan `TypeError` pada `"20" + 500` | Menolak teks `"20"`; tidak mencetak biaya maupun total |

Menjalankan `main.py` secara langsung hanya menguji data normal dan daftar kosong. Hasil uji kode awal untuk kasus lainnya diperoleh dengan memanggil fungsi `hitung_total` secara terpisah.
