import time
import random

#matrix boyutu

N = 300

#rastgele matris oluşturma
def generate_matrix(n):
    return [[random.random() for _ in range(n)] for _ in range(n)]

#matris çarpımı fonksiyonu
def multiply_matrices(a, b):
    result= [[0 for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                result [i][j] += a[i][k] * b[k][j]
    return result

print(f"Python: {N}x{N} matris çarpımı benchmark'ı başlatılıyor...")

#Veri hazırlığı
A = generate_matrix(N)
B = generate_matrix(N)

#Zaman ölçümü başlatma
start_time = time.time()

#Matris çarpımı işlemi
multiply_matrices(A, B)

#Zaman ölçümü bitiş
end_time = time.time()

print(f"İşlem süresi: {end_time - start_time:.4f} saniye")

 