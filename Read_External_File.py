## Tutorial memba file external

import io
print(3*"=","Membaca File Txt","="*3)

# "w" --> untuk writeable , "r" -> unutk readable
file = open("Read.txt",mode="r") # Setiap file yang di open harus di close

# Bisa mengetahui apakah file nya bisa dibaca atau tidak (True/False)
print(f"Status read : {file.readable()}")

# Untuk mengetahui apakah file nya bisa dibaca atau tidak (True/False)
print(f"Status write : {file.writable()}")

## Membaca Seluruh File
# File tersebut jadi bisa di baca
print(f"data yang ada keluar : \n{file.read()}")

# ## Membaca Perbaris
# # Baca Baris Pertama
# print(file.readline(),end="") # Mengubah enter (\n) menjadi string kosong -> end=""
# # Baca Baris Kedua | Baris Selanjutnya
# print(file.readline(),end="") # Mengubah enter (\n) menjadi string kosong -> end=""

## Membaca Seluruh Baris Menjadi List
# print(f"baris menjadi list : \n{file.readlines()}") # Menjadi list

## Untuk Mengetahui apakah file sudah di closed apa belum
print(f"Apakah file sudah di close? : {file.closed}")
file.close()# Setiap file yang di open harus di close
print(f"Apakah file sudah di close? : {file.closed}")

## Salah satu teknik membuka file di python
# Lebih simpkle dan lebih gampang menggunakan with daripada yang biasa
# Menggunakan with
print(3*"=","Membaca File Txt dengan With","="*3)

with open("Read.txt",mode="r") as file:
    content = file.readline()
    print(content,end="")
    print(f"Apakah file sudah di close? : {file.closed}")

print(f"Apakah file sudah di close? : {file.closed}")
