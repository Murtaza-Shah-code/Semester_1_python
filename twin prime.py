# Twin primes up to 100 (pairs of primes with difference 2)
for n in range(2, 100):
    # check if n is prime
    is_n_prime = True
    for d in range(2, n):
        if n % d == 0:
            is_n_prime = False
            break


    # # check if n+2 is prime too
    # if is_n_prime:
    #     m = n + 2
    #     if m <= 100:
    #         is_m_prime = True
    #         for d in range(2, m):
    #             if m % d == 0:
    #                 is_m_prime = False
    #                 break
    #         if is_m_prime:
    #             print(f"({n}, {m})")