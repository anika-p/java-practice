# scaling_count.py
# Reads input.txt, writes output.txt
# Counts number of sequences as described, modulo 1e9+7.

import sys, math, random
MOD = 10**9 + 7

# ---------- Miller-Rabin primality test ----------
def is_prime(n):
    if n < 2:
        return False
    small_primes = [2,3,5,7,11,13,17,19,23,29]
    for p in small_primes:
        if n % p == 0:
            return n == p
    # write n-1 = d * 2^s
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # Deterministic bases for 64-bit integers
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n-1:
            continue
        composite = True
        for _ in range(s-1):
            x = (x * x) % n
            if x == n-1:
                composite = False
                break
        if composite:
            return False
    return True

# ---------- Pollard-Rho factoring ----------
def pollards_rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    # f(x) = x^2 + c
    while True:
        x = random.randrange(2, n-1)
        y = x
        c = random.randrange(1, n-1)
        d = 1
        while d == 1:
            x = (x*x + c) % n
            y = (y*y + c) % n
            y = (y*y + c) % n
            d = math.gcd(abs(x-y), n)
            if d == n:
                break
        if d > 1 and d < n:
            return d

def factor(n, res):
    if n == 1:
        return
    if is_prime(n):
        res.append(n)
        return
    d = pollards_rho(n)
    factor(d, res)
    factor(n//d, res)

# ---------- helper for binomial with small k ----------
# compute C(N-1 + k, k) mod MOD where k small (<= ~50) and N may be huge (<=1e16)
def binom_N_minus1_plus_k_choose_k(N, k):
    if k == 0:
        return 1
    # numerator = prod_{i=1..k}(N-1+i) mod MOD
    num = 1
    base = (N - 1) % MOD
    for i in range(1, k+1):
        num = (num * ((base + i) % MOD)) % MOD
    # denom = k!
    denom = 1
    for i in range(1, k+1):
        denom = (denom * i) % MOD
    return num * pow(denom, MOD-2, MOD) % MOD

# ---------- enumerate divisors recursively ----------
def gen_divisors(primes, exps, idx=0, cur=1, cur_exp_list=None, out=None):
    if out is None:
        out = []
    if cur_exp_list is None:
        cur_exp_list = []
    if idx == len(primes):
        out.append((cur, tuple(cur_exp_list)))
        return out
    p = primes[idx]
    for e in range(exps[idx]+1):
        cur_exp_list.append(e)
        gen_divisors(primes, exps, idx+1, cur, cur_exp_list, out)
        cur_exp_list.pop()
        cur *= p
    # restore cur to original after loop:
    for _ in range(exps[idx]+1):
        # divide back by p that was multiplied each iteration
        # (At exit cur becomes multiplied by p^(exps[idx]+1), so we divide that many times.)
        cur //= p
    return out

# But above recursive with multiplying/dividing cur is messy; implement safer generator:
def gen_divisors2(primes, exps):
    res = [(1, [])]
    for p, emax in zip(primes, exps):
        new = []
        pow_p = 1
        for e in range(emax+1):
            for val, evs in res:
                new.append((val * pow_p, evs + [e]))
            pow_p *= p
        res = new
    # return list of (divisor_value, exponent_list)
    return [(val, tuple(evs)) for val, evs in res]

# ---------- main solve ----------
def solve_file(infile="final2input.txt", outfile="final2output.txt"):
    data = open(infile).read().strip().split()
    it = iter(data)
    T = int(next(it))
    out_lines = []
    for case in range(1, T+1):
        N = int(next(it)); A = int(next(it)); B = int(next(it))
        if B == 1:
            # B=1 => all multipliers must be 1. Only valid if 1 <= A
            # After N days product=1 <=A always since A>=1. So exactly 1 sequence.
            out_lines.append(f"Case #{case}: 1")
            continue
        # factor B
        factors = []
        factor(B, factors)
        # gather primes and exponents
        cnt = {}
        for p in factors:
            cnt[p] = cnt.get(p, 0) + 1
        primes = sorted(cnt.keys())
        exps = [cnt[p] for p in primes]

        # generate divisors and their exponent-vectors
        divisors = gen_divisors2(primes, exps)

        # precompute binomial values for k up to max exponent
        max_e = max(exps) if exps else 0
        # but in formula we need values for both f and e-f up to max_e
        # compute binom(N-1 + k, k) for k=0..max_e
        binom_cache = [binom_N_minus1_plus_k_choose_k(N, k) for k in range(max_e+1)]

        # For each divisor d <= A, compute product over primes:
        # ways_left = prod_p C(N-1 + f_p, f_p)
        # ways_right = prod_p C(N-1 + (e_p-f_p), e_p-f_p)
        ans = 0
        for val, evs in divisors:
            if val > A:
                continue
            ways_left = 1
            ways_right = 1
            ok = True
            for idx_p, f in enumerate(evs):
                e = exps[idx_p]
                # f and e-f are in [0, max_e]
                ways_left = (ways_left * binom_cache[f]) % MOD
                ways_right = (ways_right * binom_cache[e - f]) % MOD
            ans = (ans + (ways_left * ways_right) % MOD) % MOD

        out_lines.append(f"Case #{case}: {ans}")

    open(outfile, "w").write("\n".join(out_lines))

if __name__ == "__main__":
    # fix random seed for deterministic Pollard-Rho behavior (optional)
    random.seed(0xC0FFEE)
    solve_file("final2input.txt", "final2output.txt")
