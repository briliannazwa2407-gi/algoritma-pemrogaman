#1
x = 2
angka = 1
jumlah_tampil = 0

angka_lewati = x + 2
angka_berhenti = x + 11

print("Parameter:")
print("x =", x)
print("angka_lewati=", angka_lewati)
print("angka_berhenti=", angka_berhenti)
print("-"* 25)

while True:
    if angka == angka_berhenti:
        break
    if angka == angka_lewati:
        angka += 2
        continue
    print(angka)
    jumlah_tampil +=2
    angka += 2

print("-" * 25)
print("Jumlah angka yang ditampilkan :",jumlah_tampil)
print("Priogram selesai.")
