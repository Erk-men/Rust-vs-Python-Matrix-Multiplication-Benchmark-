# Rust vs Python: Matrix Multiplication Benchmark 🚀

Bu proje, hesaplama yoğunluklu işlemlerde (Heavy Computation) **Rust** ve **Python** arasındaki performans farkını ölçmek için geliştirilmiş bir benchmark testidir.

## 🧪 Test Senaryosu
- **İşlem:** 300x300 Matris Çarpımı (Matrix Multiplication - O(N^3))
- **Yöntem:** Optimize edilmiş kütüphaneler (NumPy vb.) kullanılmadan, saf dil performansı (Raw Performance) ölçülmüştür.
- **Donanım/Ortam:** Windows 10/11, Ryzen/Intel CPU (Kendi işlemcini buraya yazabilirsin)

## 📊 Sonuçlar

| Dil      | Süre (Saniye) |
|----------|---------------|
| 🐍 Python | 2.7788s       |
| 🦀 Rust   | 0.0194s       |

**Sonuç:** Rust, bu testte Python'dan **~143 kat daha hızlı** çalışmıştır.

![Benchmark Result Graph](benchmark_result.png)

## 🛠 Nasıl Çalıştırılır?

### Rust
```bash
cargo run --release