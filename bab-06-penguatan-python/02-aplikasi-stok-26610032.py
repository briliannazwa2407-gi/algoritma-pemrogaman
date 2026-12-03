stok = 0
jumlah_transaksi = 0
print("=== APLIKASI STOK BARANG ===")
print("1.Cek stok")
print("2.Barang masuk")
print("3.Barang keluar")
print("0.Keluar")

#Tambahkannjudul dan daftar pilihan menu di sini
while True:
    pilihan = int(input("Pilih menu: "))
    if pilihan == 0 :
        break
    elif pilihan == 1 :
        print(f"Stok saat  ini : {stok} barang")
    elif pilihan == 2:
        #Lengkapi penambahan dan pemeriksaan input pass
        tambah = int(input("Jumlah barang masuk:"))
        if tambah > 0 :
            stok += tambah
            jumlah_transaksi += 1
            print(f"Berhasil menambah{tambah}baramg.")
        else :
            print("Jumlah harus lebih dari 0.")

    elif pilihan == 3:
        #Lengkapi pengurangan dan pemeriksaan input pass
        kurang = int(input("Masukan jumlah barang keluar:"))
        if kurang <= 0:
            print("Jumlah harus lebih dari 0.")
        else :
            stok -= kurang
            jumlah_transaksi += 1
            print(f"Berhasil mengurangi{kurang}barang.")
    
    else:
        print("Pilihan tidak tersedia.")


#Lengkapi rekap akhir setelah keluar dari while
print("/n=== REKAP AKHIR ===")
print(f"Total transaksi berhasil: {jumlah_transaksi}")
print(f"Sisa stok akhir : {stok}barang.")
