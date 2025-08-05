import numpy as np

# List number biasa
list_a = [1,2,3,4,5,6,7]

# Mengunakan PIP Numpy
vector_a = np.array([1,2,3,4,5,6,7])

print(f"list_a = {list_a}")
# print(list_a**2) |akan error, Tidak bisa di dikuadrat kan kalau menggunakan list biasa 
print(f"vector_a = {vector_a}") # Ketika Menggunakan PIP , Number menjadi lebih rapih
print(f"vector_a pangkat = {vector_a**2}") # bisa menguadratkan dan yang dikuadratkan yang ada di dalamnya
print(f"vector_a  kali = {vector_a*5}") 
print(f"vector_a tambah = {vector_a+5}") 

matrix_b = np.array([(1,2),(3,4)])

print(f"matrix_b = \n{matrix_b}")
print(f"matrix_b b^2 kuadrat = \n{matrix_b**2}")

# Zeros
# Akan mengubah seluruh angka nya menjadi nol
zeros_c = np.zeros((1,2))
print(f"zeros_C = {zeros_c}")

# Ones 
# Akan mengubah seluruh angka nya menjadi satu
ones_d = np.ones((2,2))
print(f"oneds_d = {ones_d}")

hasil = matrix_b + matrix_b**2 + ones_d
print(f"Hasil matrix = \n{hasil}")