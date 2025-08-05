# Exception akan terjadi saat prorgram mengalamai error saat runtime


# # Contoh sederhana untuk menangkap exception
# # Contoh sederhana
# from math import nan
# print(5*"=","Exception","="*5)
# input_user = int(input("Masukan Angka : "))
# hasil = nan

# try:
#     hasil = 10/input_user
# except:
#     print("Input tidak boleh 0")
    
# print(f" hasil : {hasil}")

# Contoh di aplikasi
# Contoh 1
while True:
    angka = int(input("Masukan angka pembagi :"))
    try:
        hasil = 10/angka
        print(f"hasil : {hasil}")
        is_done = input("Apa masih mau melanjutkan? (y/n)")
        if is_done == "n":
            break
    except:
        print("Pembagi  bernilai 0 , Silahkan masukan input pembagi yang benar!")

print("Akhir dari program except 1")

# Contoh aplikasi untuk membuat data file.txt
# Contoh 2

try:
  with open("data.txt",mode="r") as file:
        print(file.read())

except:
    print("file data.txt tidak ditemukan , membuat data file baru")
    with open("data.txt",mode="w",encoding="utf-8") as file:
        file.write(" membuat file baru")


print("Akhir dari program except 2")
