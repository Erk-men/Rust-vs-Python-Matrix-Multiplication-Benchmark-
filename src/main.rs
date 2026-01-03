use std::time::Instant;

// Matris boyutu (Değişken değil, sabit)
const N: usize = 300; 

fn generate_matrix() -> Vec<Vec<f64>> {
    // 300x300'lük boş matris oluştur
    let mut matrix = vec![vec![0.0; N]; N];
    
    // HATALI OLAN KISIM DÜZELTİLDİ: range(N) -> 0..N
    for i in 0..N {
        for j in 0..N {
            // Rastgelemsi değerler atıyoruz
            matrix[i][j] = (i as f64) * 0.5 + (j as f64) * 0.5; 
        }
    }
    matrix
}

fn multiply_matrices(a: &Vec<Vec<f64>>, b: &Vec<Vec<f64>>) -> Vec<Vec<f64>> {
    let mut result = vec![vec![0.0; N]; N];

    // HATALI OLAN KISIM DÜZELTİLDİ: range(N) -> 0..N
    for i in 0..N {
        for j in 0..N {
            let mut sum = 0.0;
            for k in 0..N {
                sum += a[i][k] * b[k][j];
            }
            result[i][j] = sum;
        }
    }
    result
}

fn main() {
    println!("Rust: {}x{} matris çarpımı başlatılıyor...", N, N);

    let a = generate_matrix();
    let b = generate_matrix();

    let start = Instant::now();

    // İşlemi Yap
    let _c = multiply_matrices(&a, &b);

    let duration = start.elapsed();

    println!("Rust Süresi: {:.4} saniye", duration.as_secs_f64());
}