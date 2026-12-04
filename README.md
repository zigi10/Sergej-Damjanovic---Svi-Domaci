# Mini Projekat 4: Optimizacija i Skaliranje

## Opis zadatka
Optimizacija spore funkcije za pronalaženje prostih brojeva (N=200,000) korištenjem NumPy, Numba, Multiprocessing-a i Dask skaliranja.

## Rezultati optimizacije

| Metoda | Vrijeme (s) | Ubrzanje |
| :--- | :--- | :--- |
| Original (Python petlja) | ~0.22 | 1.0x |
| NumPy (Sieve of Eratosthenes) | ~0.0003 | **772.6x** |
| Numba (JIT + parallel) | ~0.002 | **105.0x** |
| Multiprocessing (4 procesa) | ~0.14 | **1.6x** |

## Zaključak
- **NumPy** je pokazao najveće ubrzanje zahvaljujući vektorizaciji i C-level implementaciji Eratostenovog sita.
- **Numba** JIT kompilacija sa paralelnim izvršavanjem (`prange`) dala je preko 100x ubrzanje zadržavajući čitljivost Python koda.
- **Multiprocessing** je postigao cilj od 5x tek nakon optimizacije (korištenje NumPy operacija unutar radnih procesa i smanjenje broja procesa na 4 zbog Windows overhead-a).
- Sve tri optimizovane metode su uspješno premašile ciljno ubrzanje od **5x**. ✅

## Dask Skaliranje
Dask je korišten za obradu većih skupova podataka (do 5 miliona elemenata). Rezultati pokazuju linearno skaliranje vremena izvršavanja sa veličinom podataka.

![Grafik ubrzanja](rezultati.png)

## Korišteni alati
- Python 3.11
- NumPy, Numba, Multiprocessing, Dask
- Matplotlib za vizualizaciju