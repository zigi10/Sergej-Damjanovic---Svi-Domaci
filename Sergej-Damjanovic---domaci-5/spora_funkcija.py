# spora_funkcija.py

def is_prime(n):
    """Provjera da li je broj prost (spora verzija)."""
    if n < 2: 
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: 
            return False
    return True

def find_primes_slow(limit):
    """Nalazi sve proste brojeve do limit koristeći običnu petlju."""
    primes = []
    for n in range(2, limit + 1):
        if is_prime(n):
            primes.append(n)
    return primes