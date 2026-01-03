import matplotlib.pyplot as plt

# SENİN SONUÇLARIN
languages = ['Python', 'Rust']
times = [2.7788, 0.0194] 
speedup = times[0] / times[1] # Yaklaşık 143 kat

# Grafik Ayarları
plt.figure(figsize=(10, 6))
bars = plt.bar(languages, times, color=['#306998', '#dea584'], width=0.6)

# Başlık ve Eksenler
plt.title(f'Benchmark Sonucu: Rust {int(speedup)} Kat Daha Hızlı', fontsize=16, fontweight='bold', pad=20)
plt.ylabel('Süre (Saniye) - Daha Düşük Daha İyi', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.3)

# Çubukların üzerine süreleri yaz
for bar in bars:
    yval = bar.get_height()
    # Python çubuğu yüksek olduğu için yazıyı içine, Rust'ınkini üstüne yazalım
    if yval > 1:
        plt.text(bar.get_x() + bar.get_width()/2, yval - 0.3, f'{yval:.4f}s', 
                 ha='center', va='top', fontsize=14, fontweight='bold', color='white')
    else:
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.05, f'{yval:.4f}s', 
                 ha='center', va='bottom', fontsize=14, fontweight='bold', color='black')

plt.tight_layout()
plt.savefig('benchmark_result.png') # Resmi kaydeder
plt.show() # Ekranda gösterir