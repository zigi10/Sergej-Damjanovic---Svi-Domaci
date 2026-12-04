# dask_skaliranje.py
import time
import dask.array as da

def run_dask_scaling():
    """Testira skaliranje na većim skupovima podataka."""
    print("\n⚡ Dask Skaliranje Test...")
    sizes = [100_000, 500_000, 1_000_000, 5_000_000]
    times = []
    
    for size in sizes:
        x = da.arange(size, chunks=size//4)
        start = time.time()
        # Operacija koja se skalira: (x*x + x).sum()
        result = (x * x + x).sum().compute()
        elapsed = time.time() - start
        times.append(elapsed)
        print(f"   N={size:>10,} | Vrijeme: {elapsed:.4f}s")
        
    return sizes, times