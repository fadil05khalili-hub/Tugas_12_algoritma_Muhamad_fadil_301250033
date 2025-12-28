# Program Nilai Mahasiswa
# Versi Sederhana untuk Pemula

file = "nilai.csv"

while True:
    print("\nMENU")
    print("1. Tambah Data")
    print("2. Tampilkan Semua Data")
    print("3. Cari Data Berdasarkan Nama")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    # 1. Tambah data mahasiswa
    if pilih == "1":
        nama = input("Nama Mahasiswa : ")
        tugas = input("Nilai Tugas    : ")
        uts = input("Nilai UTS      : ")
        uas = input("Nilai UAS      : ")

        with open(file, "a") as f:
            f.write(nama + "," + tugas + "," + uts + "," + uas + "\n")

        print("Data berhasil disimpan")

    # 2. Tampilkan semua data + rata-rata
    elif pilih == "2":
        print("\nData Nilai Mahasiswa")
        with open(file, "r") as f:
            for baris in f:
                data = baris.strip().split(",")
                rata = (int(data[1]) + int(data[2]) + int(data[3])) / 3
                print(data[0], "| Rata-rata:", rata)

    # 3. Cari data berdasarkan nama
    elif pilih == "3":
        cari = input("Masukkan nama: ")
        ketemu = False

        with open(file, "r") as f:
            for baris in f:
                data = baris.strip().split(",")
                if data[0] == cari:
                    rata = (int(data[1]) + int(data[2]) + int(data[3])) / 3
                    print("\nData ditemukan")
                    print("Nama:", data[0])
                    print("Rata-rata:", rata)
                    ketemu = True

        if ketemu == False:
            print("Data tidak ditemukan")

    # Keluar program
    elif pilih == "4":
        print("Program selesai")
        break

    else:
        print("Menu tidak tersedia")