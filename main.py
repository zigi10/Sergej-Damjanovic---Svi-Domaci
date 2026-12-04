import time
import matplotlib.pyplot as plt
from spora_funkcija import find_primes_slow
from optimizacije import find_primes_numpy, get_primes_numba, find_primes_mp
from dask_skaliranje import run_dask_scaling

LIMIT = 1_000_000

if __name__ == "__main__":
    print("=" * 60)
    print("MINI PROJEKAT 4: Optimizacija i Skaliranje")
    print("=" * 60)
    
    # 1. Original
    print("\n🔍 Originalna funkcija...")
    start = time.time()
    r_orig = find_primes_slow(LIMIT)
    t_orig = time.time() - start
    print(f"   Vrijeme: {t_orig:.4f}s | Rezultat: {len(r_orig)} brojeva")
    
    # 2. NumPy
    print("\n🚀 NumPy...")
    start = time.time()
    r_np = find_primes_numpy(LIMIT)
    t_np = time.time() - start
    print(f"   Vrijeme: {t_np:.4f}s")
    
    # 3. Numba (Warmup)
    print("🚀 Numba...")
    _ = get_primes_numba(1000) 
    
    start = time.time()
    r_nb = get_primes_numba(LIMIT)
    t_nb = time.time() - start
    print(f"   Vrijeme: {t_nb:.4f}s")
    
    # 4. Multiprocessing
    print("🚀 Multiprocessing...")
    start = time.time()
    r_mp = find_primes_mp(LIMIT)
    t_mp = time.time() - start
    print(f"   Vrijeme: {t_mp:.4f}s")
    
    # Tabela
    print("\n" + "-" * 50)
    print(f"{'Metoda':<25} {'Vrijeme (s)':<15} {'Ubrzanje'}")
    print("-" * 50)
    
    results = [("Original", t_orig), ("NumPy", t_np), ("Numba", t_nb), ("Multiproc", t_mp)]
    speedups_list = []
    
    for name, t in results:
        if t > 0:
            speedup = t_orig / t
            print(f"{name:<25} {t:<15.4f} {speedup:.1f}x")
            speedups_list.append(speedup)
        else:
            print(f"{name:<25} {t:<15.4f} Prebrzo (>1000x)")
            speedups_list.append(1000.0)
            
    # 5. Dask
    sizes, dask_times = run_dask_scaling()
    
    # 6. Grafik
    methods = ['Original', 'NumPy', 'Numba', 'Multiproc']
    
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12']
    bars = ax.bar(methods, speedups_list, color=colors, edgecolor='white')
    
    ax.set_yscale('log') 
    ax.axhline(y=5, color='red', linestyle='--', label='Cilj: 5x')
    ax.set_ylabel('Ubrzanje (x puta) - log skala')
    ax.set_title('Ubrzanje u odnosu na original (N=200,000)')
    ax.legend()
    
    for bar, s in zip(bars, speedups_list):
        label = f'{s:.1f}x' if s < 1000 else '>1000x'
        ax.text(bar.get_x() + bar.get_width()/2., s * 1.2, label, 
                ha='center', fontweight='bold')
                
    plt.tight_layout()
    plt.savefig('rezultati.png')
    plt.show()
    print("\n✅ Grafik sačuvan kao 'rezultati.png'")