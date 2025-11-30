def f(n):
    primes = [] # Lista, w której będziemy przechowywać liczby pierwsze
    num = 2 # Rozpoczynamy od liczby 2, bo to najmniejsza liczba pierwsza
    while len(primes) < n: # Dopóki nie znajdziemy n liczb pierwszych
        is_prime = True # Zakładamy, że aktualna liczba jest pierwsza
        for p in primes: # Sprawdzamy ją względem wszystkich wcześniej znalezionych liczb pierwszych
            if num % p == 0: # Jeśli dzieli się przez którąś liczbę pierwszą, nie jest pierwsza
                is_prime = False
                break
        if is_prime:
            primes.append(num) # Dodajemy do listy liczb pierwszych
        num += 1 # Sprawdzamy następną liczbę
    return primes[-1] # Zwracamy ostatnią znalezioną liczbę pierwszą

if __name__ == "__main__":
    test_n = [1, 5]
    for n in test_n:
        print(f'f({n}) returns {f(n)}')