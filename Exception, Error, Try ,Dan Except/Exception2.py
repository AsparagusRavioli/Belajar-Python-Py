# Contoh menggunakan exception

from numbers import Number

# Contoh membuat exception sendiri
def tambah(a,b):
    if not isinstance(a,Number) or not isinstance(b,Number):# akan menjadi numbers
        raise "Input harus angka" # Untuk menaikan exception nya
    return a+b

print(tambah(10,7))

# Menangkap berdasarkan exception nya
angka = 0
# try:
#     hasil = 10/angka
# except Exception as error_message:
#     print(error_message)

# Lebih sering digunakan yang ZeroDivisonError  
try:
    hasil = 10/angka
except ZeroDivisionError as error_message:
    print(error_message)
    