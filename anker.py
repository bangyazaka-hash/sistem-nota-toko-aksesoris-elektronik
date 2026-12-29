#PROGRAM TOKO AKSESORIS ELEKTRONIK "ANKER"
#I.S. : pengguna memasukkan jumlah serta rincian data barang awal (kode, nama, kategori, harga, dan stok) ke dalam list
#F.S. : menampilkan menu utama, dan pengguna dapat memilih menu untuk menampilkan data, menghitung total aset, menambah barang baru, menghapus barang, 
#       mengurutkan data berdasarkan harga atau stok, mencari barang berdasarkan kode atau nama, atau mereset semua data.

#subrutin penciptaan barang
barang = []


#subrutin pencarian
def tampilkan_tabel(daftar):
    """Menampilkan data dalam bentuk tabel rapi (helper)."""
    if not daftar:
        print(">> Data kosong!")
        return
    print("-" * 75)
    print(f"{'KODE':<8}{'NAMA BARANG':<32}{'KATEGORI':<12}{'HARGA':>12}{'STOK':>8}")
    print("-" * 75)
    for b in daftar:
        print(f"{b['kode']:<8}{b['nama']:<32}{b['kategori']:<12}"
              f"{b['harga']:>12,}{b['stok']:>8}")
    print("-" * 75)


def input_angka(prompt):
    """Helper: meminta input angka (tidak boleh negatif),
    terus diulang sampai inputnya valid."""
    while True:
        try:
            nilai = int(input(prompt))
            if nilai < 0:
                print(">> Nilai tidak boleh negatif!")
                continue
            return nilai
        except ValueError:
            print(">> Input harus berupa angka!")


def cari_kode(kode):
    if not barang:
        return -1
    urut = sorted(range(len(barang)), key=lambda i: barang[i]["kode"])
    low, high = 0, len(urut) - 1
    while low <= high:
        mid = (low + high) // 2
        kode_mid = barang[urut[mid]]["kode"]
        if kode_mid == kode:
            return urut[mid]              
        elif kode_mid < kode:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def cari_nama(kata_kunci):
    hasil = []
    for i, b in enumerate(barang):
        if kata_kunci.lower() in b["nama"].lower():
            hasil.append(i)
    return hasil


def input_barang_baru():
    kode = input("Kode barang  : ").strip().upper()
    if not kode:
        print(">> Kode tidak boleh kosong!")
        return False
    if cari_kode(kode) != -1:                    # cek kode unik
        print(">> Gagal! Kode sudah terdaftar.")
        return False
    nama     = input("Nama barang  : ")
    kategori = input("Kategori     : ")
    harga    = input_angka("Harga        : ")
    stok     = input_angka("Stok         : ")
    barang.append({"kode": kode, "nama": nama,
                   "kategori": kategori, "harga": harga, "stok": stok})
    return True


#subrutin penciptaan data awal
def ciptakan_data():
    print("\n=== PENCIPTAAN DATA AWAL ===")
    print("Data masih kosong, silakan input data barang Anda sendiri.")
    jumlah = input_angka("Berapa jumlah barang yang akan didata? ")
    if jumlah == 0:
        print(">> Tidak ada data yang diciptakan, data tetap kosong.")
        return
    for no in range(1, jumlah + 1):
        print(f"\n--- Barang ke-{no} dari {jumlah} ---")
        while not input_barang_baru():           # ulangi bila input gagal
            print(">> Silakan ulangi input barang ini.")
    print(f"\n>> Penciptaan data selesai! Total data: {len(barang)}")


# ============== SUBRUTIN SESUAI MENU (1-11) ==================

# --- 1. Traversal 1: Tampilkan Semua Barang -----------------
def tampilkan_semua():
    print("\n=== DAFTAR SEMUA BARANG ANKER ===")
    tampilkan_tabel(barang)

# --- 2. Traversal 2: Hitung Total Nilai Aset -----------------
def hitung_total_aset():
    print("\n=== TOTAL NILAI ASET ===")
    total = 0
    for b in barang:          # traversal seluruh data
        total += b["harga"] * b["stok"]
    print(f"Total aset : Rp{total:,}")
    return total

# --- 3. Penambahan: Tambah Barang Baru ----------------------
def tambah_barang():
    print("\n=== TAMBAH BARANG BARU ===")
    if input_barang_baru():
        print(">> Barang berhasil ditambahkan!")

# --- 4. Penghapusan: Hapus Barang ---------------------------
def hapus_barang():
    print("\n=== HAPUS BARANG ===")
    kode = input("Masukkan kode barang: ").strip().upper()
    idx = cari_kode(kode)
    if idx == -1:
        print(">> Barang tidak ditemukan!")
    else:
        print(f">> '{barang[idx]['nama']}' dihapus.")
        barang.pop(idx)

# --- 5. Pengurutan Harga Ascending (metode Bubble Sort) -----
def urutkan_harga_asc_bubble():
    print("\n=== URUTKAN HARGA TERENDAH -> TERTINGGI (ASC - BUBBLE SORT) ===")
    n = len(barang)
    for i in range(n - 1):                 # bubble sort
        for j in range(n - i - 1):
            if barang[j]["harga"] > barang[j + 1]["harga"]:
                barang[j], barang[j + 1] = barang[j + 1], barang[j]
    print(">> Berhasil diurutkan!")
    tampilkan_tabel(barang)

# --- 6. Pengurutan Harga Descending (metode Bubble Sort) ----
def urutkan_harga_desc_bubble():
    print("\n=== URUTKAN HARGA TERTINGGI -> TERENDAH (DESC - BUBBLE SORT) ===")
    n = len(barang)
    for i in range(n - 1):                 # bubble sort (dibalik)
        for j in range(n - i - 1):
            if barang[j]["harga"] < barang[j + 1]["harga"]:
                barang[j], barang[j + 1] = barang[j + 1], barang[j]
    print(">> Berhasil diurutkan!")
    tampilkan_tabel(barang)

# --- 7. Pengurutan Stok Ascending (metode Selection Sort) ----
def urutkan_stok_asc_selection():
    print("\n=== URUTKAN STOK TERSEDIKIT -> TERBANYAK (ASC - SELECTION SORT) ===")
    n = len(barang)
    for i in range(n - 1):                 # selection sort (cari MIN)
        min_idx = i
        for j in range(i + 1, n):
            if barang[j]["stok"] < barang[min_idx]["stok"]:
                min_idx = j
        barang[i], barang[min_idx] = barang[min_idx], barang[i]
    print(">> Berhasil diurutkan!")
    tampilkan_tabel(barang)

# --- 8. Pengurutan Stok Descending (metode Selection Sort) ---
def urutkan_stok_desc_selection():
    print("\n=== URUTKAN STOK TERBANYAK -> TERSEDIKIT (DESC - SELECTION SORT) ===")
    n = len(barang)
    for i in range(n - 1):                 # selection sort (cari MAX)
        max_idx = i
        for j in range(i + 1, n):
            if barang[j]["stok"] > barang[max_idx]["stok"]:
                max_idx = j
        barang[i], barang[max_idx] = barang[max_idx], barang[i]
    print(">> Berhasil diurutkan!")
    tampilkan_tabel(barang)

# --- 9. Pencarian Data Unik: Cari berdasarkan Kode ----------
def menu_cari_kode():
    print("\n=== CARI BERDASARKAN KODE (BINARY SEARCH - DATA UNIK) ===")
    kode = input("Masukkan kode: ").strip().upper()
    idx = cari_kode(kode)
    if idx == -1:
        print(">> Barang tidak ditemukan!")
    else:
        tampilkan_tabel([barang[idx]])

# --- 10. Pencarian Data Tidak Unik: Cari berdasarkan Nama ---
def menu_cari_nama():
    print("\n=== CARI BERDASARKAN NAMA (LINEAR SEARCH - DATA TIDAK UNIK) ===")
    kata_kunci = input("Masukkan nama/kata kunci: ")
    idx_list = cari_nama(kata_kunci)
    if not idx_list:
        print(">> Tidak ada barang dengan nama tersebut.")
    else:
        print(f">> Ditemukan {len(idx_list)} barang:")
        tampilkan_tabel([barang[i] for i in idx_list])

# --- 11. Penghancuran: Reset Semua Data ---------------------
def reset_data():
    print("\n=== HANCURKAN / RESET SEMUA DATA ===")
    konfirmasi = input("Yakin hancurkan semua data? (y/n): ").lower()
    if konfirmasi == "y":
        barang.clear()
        print(">> Semua data berhasil dihancurkan/direset!")
    else:
        print(">> Reset dibatalkan.")


# ================== PROGRAM UTAMA ============================
def main():
    ciptakan_data()      # Proses 0: penciptaan data oleh pengguna
    while True:
        print("""
==================================================================
     TOKO AKSESORIS ELEKTRONIK "ANKER"
==================================================================
 1. Tampilkan Semua Barang (Traversal 1)
 2. Hitung Total Nilai Aset (Traversal 2)
 3. Tambah Barang Baru (Penambahan)
 4. Hapus Barang (Penghapusan)
 5. Urutkan Harga Terendah -> Tertinggi (Asc - Bubble Sort)
 6. Urutkan Harga Tertinggi -> Terendah (Desc - Bubble Sort)
 7. Urutkan Stok Tersedikit -> Terbanyak (Asc - Selection Sort)
 8. Urutkan Stok Terbanyak -> Tersedikit (Desc - Selection Sort)
 9. Cari Barang berdasarkan Kode (Unik - Binary Search)
10. Cari Barang berdasarkan Nama (Tidak Unik - Linear Search)
11. Hancurkan / Reset Semua Data (Penghancuran)
 0. Keluar Program
==================================================================""")
        pilih = input("Pilih Menu [0-11]: ").strip()

        if   pilih == "1": tampilkan_semua()
        elif pilih == "2": hitung_total_aset()
        elif pilih == "3": tambah_barang()
        elif pilih == "4": hapus_barang()
        elif pilih == "5": urutkan_harga_asc_bubble()
        elif pilih == "6": urutkan_harga_desc_bubble()
        elif pilih == "7": urutkan_stok_asc_selection()
        elif pilih == "8": urutkan_stok_desc_selection()
        elif pilih == "9": menu_cari_kode()
        elif pilih == "10": menu_cari_nama()
        elif pilih == "11": reset_data()
        elif pilih == "0":
            print(">> Terima kasih, program ditutup.")
            break
        else:
            print(">> Pilihan tidak valid!")

if __name__ == "__main__":
    main()