"""Exact checks for the first 128 rows. Run with Python 3.9 or later."""
from math import comb

N = 128
catalan = [1]
for r in range(1, N // 2):
    catalan.append(sum(catalan[i]*catalan[r-1-i] for i in range(r)))
# Nonzero coefficients of x f2(x).
steps = [(2*i+2, a) for i, a in enumerate(catalan)]

def columns(g):
    even = g[:]
    for _ in range(N//2):
        yield even
        nxt = [sum(a*even[n-i] for i,a in steps if i <= n) for n in range(N)]
        yield [nxt[n] + (even[n-1] if n else 0) for n in range(N)]
        even = nxt

P = list(columns([0 if n%2 else 4**(n//2) for n in range(N)]))
V = list(columns([0 if n%2 else comb(n,n//2) for n in range(N)]))
count = 0
for n in range(N):
    bits = format(n, 'b') if n else ''
    poly = [1]
    for i,b in enumerate(reversed(bits)):
        if b == '0':
            poly += [0]*(2**i-len(poly)) + poly[:]
    terms = [0]*(n+1)
    for k in range(n+1):
        m = 2*n-k
        v = comb(m%2,n%2)*comb(m//2,n//2)
        assert V[k][n] == v
        assert v%2 == P[k][n]%2 == comb(m,n)%2 == int((n & (n-k)) == 0)
        terms[n-k] = v%2
        count += 1
    assert terms == poly+[0]*(n+1-len(poly))
    assert sum(terms) == 2**bits.count('0')
assert (V[0][2], P[0][2]) == (2,4)
print(f"Rows 0 through {N-1}, {count} positions. All integer and parity identities agree.")

from itertools import combinations

def entry(a, b):
    return comb(a % 2, b % 2) * comb(a // 2, b // 2)

def row(p, n, vertical):
    a = (p - 1) * n
    mask = a if vertical else p * n
    poly = 1
    for i in range(n.bit_length()):
        if bool(mask & (1 << i)) != vertical:
            poly *= 1 + (1 << (1 << i))
    poly %= 1 << (n + 1)
    values = [entry(a+d, a) if vertical else entry(p*n, p*n-d)
              for d in range(n+1)]
    assert poly == sum((v % 2) << d for d, v in enumerate(values))
    return poly

for vertical in (True, False):
    rows = {p: [row(p, n, vertical) for n in range(66)] for p in range(1, 66)}
    for p, seq in rows.items():
        counts = [bin(seq[n]).count("1") for n in (1, 2)]
        assert counts == [1 + p%2, 1 + p%2 + int(vertical)]
    for p, q in combinations(rows, 2):
        power = (q-p) & -(q-p)
        first = 1 if power == 1 else 1 + power
        assert rows[p][:first] == rows[q][:first]
        delta = bin(rows[p][first]).count("1") - bin(rows[q][first]).count("1")
        assert abs(delta) == (1 if power == 1 else 1 + p%2)
    if not vertical:
        for n in range(1, 66):
            assert bin(rows[2][n]).count("1") == 2**(bin(n).count("1")-1)
print("Both directions, parameters 1 to 65, rows 0 to 65. All supports and first differences agree.")


for n in range(1, 128):
    ballot = [comb(n-1+d, d) - (comb(n-1+d, d-1) if d else 0) for d in range(n)]
    assert [b%2 for b in ballot]+[0] == [V[n-d][n]%2 for d in range(n+1)]
    assert sum(v%2 for v in ballot) == 2**bin(n)[2:].count("0")
    w = [comb(2*n,d)%2 for d in range(n+1)]
    assert w == [comb(2*n-2**n.bit_length(),d)%2 for d in range(n+1)]
    assert sum(w) == 2**(bin(n).count("1")-1)
    assert sum(P[k][n]%2 for k in range(1,n+1)) == sum(v%2 for v in ballot)
print("Rows 1 through 127. Ballot, truncated Pascal and shifted column counts agree.")

# Example 7 uses x + x^2 C(x) in column 1.
example = [V[k][3] for k in range(4)]
example[1] = V[0][2] + V[0][1]*catalan[0] + V[0][0]*catalan[1]
assert example == [0, 3, 0, 1] and [V[k][3] for k in range(4)] == [0, 2, 0, 1]

# Encode a polynomial over F_2 by the bits of an integer.
exponents = [1 << i for i in range(N.bit_length()) if 1 << i < N]
power = 1
shifted = [0]*(N-1)
for k in range(N):
    assert power == sum((P[k][n]%2) << n for n in range(N))
    if k:
        for n in range(1, N):
            shifted[n-1] += (power >> n) & 1
    product = 0
    for j in exponents:
        product ^= power << j
    power = product % (1 << N)
assert shifted == [2**bin(n+1)[2:].count("0") for n in range(N-1)]
print("Example 7 at row 3 and Rueppel powers through degree 127 agree.")
