# __Main__ adalah top code enviroment

# __name__ = "__main__" akan terjadi jika ada di program/file utama

## __name__ pada file program utama
print(f"Nilai_name_pada main.py : {__name__}")

# Deklarasi 
def fungsi_tambah(a:int,b:int) -> int:
    return a+b


# fungsi/program tambah

if __name__ == "__main__":
    angka1 = 10
    angka2 = 7
    hasil = fungsi_tambah(angka1,angka2)
    print(f"hasil dari fungsi tambah = {hasil}")
    

## Mengimport package | Main Gerbang Program
import MainGerbangProgram # akan berlaku jika di panggil di terminal 
