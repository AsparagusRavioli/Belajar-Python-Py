
# Standard library time and date
import datetime

data_waktu = datetime.datetime.now()
print(f"Date time now : {data_waktu}")
print(f"Tahun : {data_waktu.year}")
print(f"bulan : {data_waktu.month}")
print(f"hari : {data_waktu.strftime('%A')}")

# Standard library collections | Kumpulan2 data , seperti array,list dll
from collections import Counter # Counter sebagai helper , untuk menghitung jumlah member

data = ["a","b","c","d","b","a","a","a","b"]
data_count = Counter(data)

print(f"Data count : {data_count}")
print(f"Data a : {data_count['a']}")
print(f"Data b : {data_count['b']}")

# Standard Library Memabaca file | Kita bisa membaca sebuah file/teks
import io

file = io.open("file_text.txt","r") 
print(file.read())


