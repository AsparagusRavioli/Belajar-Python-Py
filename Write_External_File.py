# 1.Mode Write (w)

# dia akan membuat file baru , jika tidak ada
# Jika belum membuat file.txt kita bisa membuat nya di sini
# Namun jeleknya Mode write bisa overwrite
# lalu akan overwrite isinya
# Ketika menggukanan write wajib ada encodingnya, agar jelas karakter nya apa saja
with open("Write.txt",mode="w",encoding="utf-8") as file:
    file.write("Kanya si byuuutipull") # akan langsung tertulis di file Write.txt

with open("Write.txt",mode="w",encoding="utf-8") as file:
    file.write("Overwrite")
    
# 2. Mode append (a)
with open("Write1.txt",mode="w",encoding="utf-8") as file:
    file.write("Kanyaa si juragan risma\n")
    
with open("Write1.txt",mode="a",encoding="utf-8") as file:
    file.write("Oyen si rakus\n")

with open("Write1.txt",mode="a",encoding="utf-8") as file:
    file.write("Akan bertambah lagi dengan append")
    
# Mode r+
# Dengan Menggunakan r+ kita bisa mengubah posisi file sesuai dengan yang kita inginkan

with open("Write2.txt",mode="w",encoding="utf-8") as file:
    file.write("Write_3\n")
    
with open("Write2.txt",mode="r+",encoding="utf-8") as file:
    file.write("baris-1\n")
    file.write("baris-2\n")
    file.write("baris-3\n")
    file.write("baris-4\n")

with open("Write2.txt",mode="r+",encoding="utf-8") as file:
    write = file.read()
    print(write,end="")
    
with open("Write2.txt",mode="r+",encoding="utf-8") as file:
    file.write("Kanya biutipul\n") # akan menimpa isi teks sesuai dengan panjang data , Write2.txt
    file.write("kecap ibas anya\n")  # akan menimpa isi teks sesuai dengan panjang data , Write2.txt
    
