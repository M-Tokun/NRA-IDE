#!/usr/bin/env python3
"""Generate C specialized to one instance: modulus M and element values baked in
as compile-time constants.  Emits branch-and-bound DFS with two prune rules:
  (A) bound pruning  : cur > target  or  cur + suffix_sum < target
  (B) residue pruning: (target-cur) mod M not reachable by the suffix
Rule (B) is sound: if the needed residue is unreachable, no subset of the
suffix can hit the needed value."""
import sys

def splitmix64(s):
    s = (s + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = s
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return s, z ^ (z >> 31)

def gen_instance(seed, n, bits, yes):
    s = seed; a = []
    rng = (1 << bits) if bits < 64 else (1 << 64) - 1
    for _ in range(n):
        s, v = splitmix64(s); a.append(v % rng + 1)
    if yes:
        t = 0
        for i in range(n):
            s, v = splitmix64(s)
            if v & 1: t += a[i]
    else:
        tot = sum(a); s, v = splitmix64(s); t = v % (tot or 1)
    return a, t

def emit(seed, n, bits, yes, M, use_residue):
    a, target = gen_instance(seed, n, bits, yes)
    order = sorted(range(n), key=lambda i: -a[i])      # descending helps bounds
    av = [a[i] for i in order]
    suf = [0]*(n+1)
    for i in range(n-1, -1, -1): suf[i] = suf[i+1] + av[i]
    # suffix reachable residues mod M as python ints (bitmask of M bits)
    reach = [0]*(n+1); reach[n] = 1
    for i in range(n-1, -1, -1):
        r = reach[i+1]; sh = av[i] % M
        rot = ((r << sh) | (r >> (M - sh))) & ((1 << M) - 1) if sh else r
        reach[i] = r | rot
    W = (M + 63)//64
    def words(x): return [ (x >> (64*k)) & 0xFFFFFFFFFFFFFFFF for k in range(W) ]
    L = []
    L.append('#include <stdint.h>\n#include <stdio.h>\n#include <time.h>\n')
    L.append(f'#define N {n}\n#define M {M}\n#define WORDS {W}\n')
    L.append(f'static const uint64_t TARGET = {target}ULL;\n')
    L.append('static const uint64_t A[N] = {' + ','.join(f'{v}ULL' for v in av) + '};\n')
    L.append('static const uint64_t SUF[N+1] = {' + ','.join(f'{v}ULL' for v in suf) + '};\n')
    L.append('static const uint64_t REACH[N+1][WORDS] = {\n')
    for i in range(n+1):
        L.append('  {' + ','.join(f'{w}ULL' for w in words(reach[i])) + '},\n')
    L.append('};\n')
    L.append('static uint64_t nodes = 0, found = 0;\n')
    L.append('''
static void dfs(int i, uint64_t cur) {
    nodes++;
    /* all elements are >= 1, so once cur == TARGET no extension can match and
       every deeper "skip" path would re-find the same subset: return here so
       each distinct subset is counted exactly once. */
    if (cur == TARGET) { found++; return; }
    if (i == N) return;
    if (cur > TARGET) return;
    if (cur + SUF[i] < TARGET) return;
''')
    if use_residue:
        L.append('''    {
        uint64_t need = TARGET - cur;
        uint64_t r = need % M;
        if (!((REACH[i][r >> 6] >> (r & 63)) & 1ULL)) return;
    }
''')
    L.append('''    dfs(i + 1, cur + A[i]);
    dfs(i + 1, cur);
}
int main(void) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    dfs(0, 0);
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + (t1.tv_nsec - t0.tv_nsec) * 1e-9;
    printf("n=%d M=%d residue=%d target=%llu found=%llu nodes=%llu time=%.6f\\n",
           N, M, ''' + ('1' if use_residue else '0') + ''',
           (unsigned long long)TARGET, (unsigned long long)found,
           (unsigned long long)nodes, dt);
    return 0;
}
''')
    return ''.join(L)

if __name__ == '__main__':
    seed, n, bits, yes, M, ur, out = (int(sys.argv[1]), int(sys.argv[2]),
        int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7])
    open(out, 'w').write(emit(seed, n, bits, yes, M, ur))
