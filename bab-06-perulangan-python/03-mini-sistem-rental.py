x = 2
y = 3
z = 32

total_sewa = 0
jumlah_transaksi = 0

persen_diskon = 5 + x
batas_diskon = 300000 + z * 1000

print("===PARAMETER RENTAL===")
print(f"Nilai x = {x}, y = {y}, z = {z}")
print(f"Diskon : {persen_diskon}% (untuk total sewa minimal Rp {batas_diskon:,})\n")


print("===DAFTAR KENDARAAN===")
print("1. Sepeda        : Rp 20.000 / hari")
print("2. Motor Matic   : Rp 75.000 / hari")
print("3. Motor Sport   : Rp 100.000 / hari")
print("4. Mobil         : Rp 300.000 / hari")
print("0. Selesai")
print("=========================\n")

while True:
    pilihan = int(input( "Masukan kode kendaraan (0 untuk selesai): "))

    if pilihan == 0:
        break
    elif pilihan == 1:
        harga = 20000
    elif pilihan == 2:
        harga = 75000
    elif pilihan == 3:
        harga = 100000
    elif pilihan == 4:
             harga = 300000  
    else:
         print("Pilihan tidak valid! Silahkan maskkannkode 0 - 4.\n") 

    lama_sewa = int(input("Masukkan lama sewa (hari):"))
    if lama_sewa < 1:
         print("lama sewa minimal 1 hari! Transaksi dibatasi dibatalkan\n")
         continue

    subtotal = harga * lama_sewa
    total_sewa += subtotal
    jumlah_transaksi += 1

    print(f"Subtotal transaksi ini : Rp {subtotal:,}\n")

if total_sewa >= batas_diskon:
    diskon = total_sewa - diskon
else:
     diskon = 0

total_bayar = total_sewa - diskon

print("\n===RINGKASAN TRANSAKSI RENTAL===")
print(f"Jumlah Transaksi        : {jumlah_transaksi}")
print(f"Total Sebelum Diskon    : Rp {total_sewa:,}")
print(f"Diskon ({persen_diskon}%")
print(f"Total Bayar             : Rp {total_bayar:,}")
