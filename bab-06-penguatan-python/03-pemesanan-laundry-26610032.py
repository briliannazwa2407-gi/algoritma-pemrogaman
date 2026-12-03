jumlah_total = 0
total = 0
print("=== MENU LAYANAN LAUNDRY ===")
print("1.Cucu kering - Rp5.000 / kg")
print("2.Cucu strika - Rp8.000 / kg")
print("3.Exspres - Rp12.000 / kg")
print("4.Selesai")
print("==============================")

while True:
    kode =int(input("Masukkan kode pilihan: "))

    if kode == 0:
        break
    elif kode ==1:
        harga = 5000
    elif kode ==2:
        harga = 8000
    elif kode ==3:
        harga = 12000
    else:
        print("Kode pilihan tidak valid! Silahkan coba lagi.")
        continue

    berat =int(input("Masukkan berat cucian (kg):"))
    if berat<1:
        print("Berat cucian minimal 1kg! Silahkan ulangi.")
        continue

    subtotal = harga * berat
    jumlah_total += berat
    total += subtotal
    print(f"Subtotal layanan : Rp{subtotal}")

if total>= 100000:
    diskon = total * 10 // 100
else:
    diskon = 0

total_bayar = total - diskon

print("/n === RINGKASAN TRANSAKSI ===")
print(f"Jumlah total berat:{jumlah_total} kg")
print(f"Total sebelum diskon : Rp{total}")
print(f"Diskon : Rp[{diskon}]")
print(f"Total bayar : Rp{total_bayar}")
