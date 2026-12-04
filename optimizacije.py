import numpy as np
from numba import njit, prange
from multiprocessing import Pool
from spora_funkcija import is_prime 

# --- 1. NumPy ---
def find_primes_numpy(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = False
    return np.where(sieve)[0].tolist()

# --- 2. Numba ---
@njit(parallel=True)
def _numba_core(limit):
    count = 0
    temp = np.empty(limit // 2, dtype=np.int64)
    for n in prange(2, limit + 1):
        is_p = True
        sqrt_n = int(n**0.5) 
        for i in range(2, sqrt_n + 1):
            if n % i == 0:
                is_p = False
                break
        if is_p:
            temp[count] = n
            count += 1
    return temp[:count]

def get_primes_numba(limit):
    arr = _numba_core(limit)
    return arr.tolist()

# --- 3. Multiprocessing (GLOBALNA FUNKCIJA DA RADI NA WINDOWSU) ---
def _mp_worker(args):
    """Globalna funkcija za radnike - koristi NumPy za brzinu"""
    start, end = args
    size = end - start + 1
    sieve = np.ones(size, dtype=bool)
    sieve[:2] = False
    
    # Optimizovano sito unutar procesa
    limit_sqrt = int(end**0.5) + 1
    for i in range(2, limit_sqrt):
        if sieve[i]:
            # Računamo offset unutar chunka
            first_multiple = max(i*i, ((start + i - 1) // i) * i)
            sieve[first_multiple - start::i] = False
            
    primes = np.where(sieve)[0] + start
    return primes.tolist()

def find_primes_mp(limit, chunks=4):
    """Optimizovani multiprocessing sa NumPy unutar procesa"""
    chunk_size = limit // chunks
    ranges = []
    for i in range(chunks):
        s = i * chunk_size + 2
        e = min((i + 1) * chunk_size + 1, limit)
        if s < e:
            ranges.append((s, e))
            
    with Pool(processes=chunks) as pool:
        results = pool.map(_mp_worker, ranges)
        
    all_primes = []
    for chunk in results:
        all_primes.extend(chunk)
    return sorted(all_primes)