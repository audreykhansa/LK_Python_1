data_mahasiswa = {}

def tambah_mahasiswa():
    """Fungsi untuk menambahkan data mahasiswa baru."""
    print("\n--- Tambah Mahasiswa ---")
    while True:
        nim = input("Masukkan NIM (contoh: 24515070111101): ").strip()
        if not nim:
            print("NIM tidak boleh kosong. Silakan coba lagi.")
            continue
        if nim in data_mahasiswa:
            print(f"⚠️ Error: Mahasiswa dengan NIM {nim} sudah terdaftar.")
            return
        break

    nama = input("Masukkan Nama: ").strip()
    prodi = input("Masukkan Program Studi: ").strip()

    while True:
        try:
            ipk_str = input("Masukkan IPK (contoh: 3.50): ").replace(',', '.')
            ipk = float(ipk_str)
            if 0.0 <= ipk <= 4.0:
                break
            else:
                print("⚠️ Error: IPK harus berada dalam rentang 0.0 hingga 4.0.")
        except ValueError:
            print("⚠️ Error: Format IPK tidak valid. Harap masukkan angka.")

    data_mahasiswa[nim] = {
        'Nama': nama,
        'Prodi': prodi,
        'IPK': ipk
    }
    print(f"\n✅ Mahasiswa dengan NIM {nim} berhasil ditambahkan.")

def tampilkan_semua_mahasiswa():
    """Fungsi untuk menampilkan semua data mahasiswa yang terdaftar."""
    print("\n--- Daftar Semua Mahasiswa ---")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa yang terdaftar.")
        return

    print("-" * 50)
    print(f"{'NIM':<15}{'Nama':<20}{'Prodi':<10}{'IPK':>5}")
    print("-" * 50)

    for nim, data in data_mahasiswa.items():
        print(f"{nim:<15}{data['Nama']:<20}{data['Prodi']:<10}{data['IPK']:>5.2f}")

    print("-" * 50)
    print(f"Total Mahasiswa: {len(data_mahasiswa)}")

def cari_mahasiswa_berdasarkan_nim():
    """Fungsi untuk mencari dan menampilkan data mahasiswa berdasarkan NIM."""
    print("\n--- Cari Mahasiswa ---")
    nim_cari = input("Masukkan NIM mahasiswa yang dicari: ").strip()

    if nim_cari in data_mahasiswa:
        data = data_mahasiswa[nim_cari]
        print(f"\n✅ Data Mahasiswa Ditemukan:")
        print(f"  NIM    : {nim_cari}")
        print(f"  Nama   : {data['Nama']}")
        print(f"  Prodi  : {data['Prodi']}")
        print(f"  IPK    : {data['IPK']:.2f}")
    else:
        print(f"❌ Error: Mahasiswa dengan NIM {nim_cari} tidak ditemukan.")

def hapus_mahasiswa_berdasarkan_nim():
    """Fungsi untuk menghapus data mahasiswa berdasarkan NIM."""
    print("\n--- Hapus Mahasiswa ---")
    nim_hapus = input("Masukkan NIM mahasiswa yang akan dihapus: ").strip()

    if nim_hapus in data_mahasiswa:
        del data_mahasiswa[nim_hapus]
        print(f"✅ Mahasiswa dengan NIM {nim_hapus} berhasil dihapus.")
    else:
        print(f"❌ Error: Mahasiswa dengan NIM {nim_hapus} tidak ditemukan.")

def tampilkan_menu():
    """Fungsi untuk menampilkan menu utama."""
    print("\n====================================")
    print("APLIKASI PENDAFTARAN MAHASISWA BARU")
    print("====================================")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa berdasarkan NIM")
    print("4. Hapus Mahasiswa berdasarkan NIM")
    print("5. Keluar")
    print("------------------------------------")

def main():
    """Fungsi utama untuk menjalankan program."""
    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan Anda (1-5): ").strip()

        if pilihan == '1':
            tambah_mahasiswa()
        elif pilihan == '2':
            tampilkan_semua_mahasiswa()
        elif pilihan == '3':
            cari_mahasiswa_berdasarkan_nim()
        elif pilihan == '4':
            hapus_mahasiswa_berdasarkan_nim()
        elif pilihan == '5':
            print("\nTerima kasih telah menggunakan aplikasi ini. Sampai jumpa!")
            break
        else:
            print("⚠️ Pilihan tidak valid. Silakan masukkan angka antara 1 sampai 5.")

if __name__ == "__main__":
    main()
