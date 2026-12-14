TARIF_PER_HALAMAN = 500


def hitung_total(daftar_halaman):
    if not daftar_halaman:
        print("Pesan: Data kosong. Total biaya tidak dihitung.")
        return None

    for halaman in daftar_halaman:
        if isinstance(halaman, bool) or not isinstance(halaman, int) or halaman <= 0:
            print(
                f"Pesan: Data tidak valid ditemukan ({halaman!r}). "
                "Jumlah halaman harus bilangan bulat positif. Total biaya tidak"
                " dihitung."
            )
            return None

    total = 0
    for halaman in daftar_halaman:
        biaya = halaman * TARIF_PER_HALAMAN
        print("Biaya:", biaya)
        total = total + biaya
    return total


def hitung_rata_rata(daftar_halaman):
    total = hitung_total(daftar_halaman)
    if total is None:
        return None
    return total / len(daftar_halaman)


if __name__ == "__main__":
    kasus_uji = [
        ("Normal", list((10, 20, 15))),
        ("Satu elemen", list((10,))),
        ("Data kosong", []),
        ("Tidak valid (nol)", list((10, 0, 15))),
        ("Tidak valid (negatif)", list((10, -5, 15))),
        ("Tidak valid (bukan integer)", [10, "20", 15]),
    ]

    for nama, data in kasus_uji:
        print(f"=== {nama}: {data} ===")
        total = hitung_total(data)
        if total is not None:
            print("Total:", total)
            print("Rata-rata:", total / len(data))
        print()
