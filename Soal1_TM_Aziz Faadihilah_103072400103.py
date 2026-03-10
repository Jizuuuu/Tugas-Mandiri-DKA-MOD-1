nama = input("Masukkan nama: ")
# meminta input nilai" dibawah ini lalu mengubahnya menjadi tipe data float
nilai_tugas = float(input("Nilai tugas: "))
nilai_uts = float(input("Nilai UTS: "))
nilai_uas = float(input("Nilai UAS: "))

nilai_akhir= (nilai_tugas * 20/100) + (nilai_uts * 35/100) + (nilai_uas * 45/100) # menghitung nilai akhir berdasarkan bobot

print("--------")
print("Nama :", nama)
print("Nilai tugas : ",nilai_tugas) 
print("Nilai uts : " ,nilai_uts)
print("Nilai uas : " ,nilai_uas) 
print("Nilai akhir : %.2f" % nilai_akhir) # menampilkan format 2 angka di belakang koma sesuai output di yugasnya

