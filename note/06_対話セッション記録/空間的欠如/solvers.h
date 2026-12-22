#ifndef SSUM_SOLVERS_H
#define SSUM_SOLVERS_H
#include "common.h"

/* ---- 1. exhaustive 2^n, Gray code ---- */
static uint64_t brute_count(const uint64_t *a, int n, uint64_t target) {
    uint64_t count = (target == 0), sum = 0, total = 1ULL << n;
    for (uint64_t i = 1; i < total; i++) {
        int b = __builtin_ctzll(i);
        uint64_t prev = (i - 1) ^ ((i - 1) >> 1);
        if (prev & (1ULL << b)) sum -= a[b]; else sum += a[b];
        if (sum == target) count++;
    }
    return count;
}

/* ---- 2. meet-in-the-middle 2^(n/2) ---- */
static int cmp64(const void *x, const void *y) {
    uint64_t a = *(const uint64_t *)x, b = *(const uint64_t *)y;
    return (a > b) - (a < b);
}
static uint64_t mitm_count(const uint64_t *a, int n, uint64_t target) {
    int nl = n / 2, nr = n - nl;
    uint64_t NL = 1ULL << nl, NR = 1ULL << nr;
    uint64_t *L = malloc(NL * 8), *R = malloc(NR * 8);
    if (!L || !R) { fprintf(stderr, "oom\n"); exit(2); }
    L[0] = 0;
    for (uint64_t i = 1; i < NL; i++) { int b = 63 - __builtin_clzll(i); L[i] = L[i ^ (1ULL << b)] + a[b]; }
    R[0] = 0;
    for (uint64_t i = 1; i < NR; i++) { int b = 63 - __builtin_clzll(i); R[i] = R[i ^ (1ULL << b)] + a[nl + b]; }
    qsort(R, NR, 8, cmp64);
    uint64_t count = 0;
    for (uint64_t i = 0; i < NL; i++) {
        if (L[i] > target) continue;
        uint64_t need = target - L[i], lo = 0, hi = NR;
        while (lo < hi) { uint64_t m = lo + (hi - lo) / 2; if (R[m] < need) lo = m + 1; else hi = m; }
        uint64_t s = lo; hi = NR;
        while (lo < hi) { uint64_t m = lo + (hi - lo) / 2; if (R[m] <= need) lo = m + 1; else hi = m; }
        count += lo - s;
    }
    free(L); free(R);
    return count;
}

/* ---- 3. pseudo-polynomial counting DP (independent 3rd implementation) ---- */
static uint64_t dp_count(const uint64_t *a, int n, uint64_t target) {
    uint64_t tot = 0;
    for (int i = 0; i < n; i++) tot += a[i];
    if (target > tot) return 0;
    uint64_t *dp = calloc(target + 1, 8);
    if (!dp) { fprintf(stderr, "oom dp\n"); exit(2); }
    dp[0] = 1;
    for (int i = 0; i < n; i++) {
        uint64_t v = a[i];
        if (v > target) continue;
        for (uint64_t s = target; s >= v; s--) dp[s] += dp[s - v];
    }
    uint64_t r = dp[target]; free(dp); return r;
}

/* ---- 4. bit-parallel reachability (64 sums per word) ---- */
static int bitset_exists(const uint64_t *a, int n, uint64_t target) {
    uint64_t tot = 0;
    for (int i = 0; i < n; i++) tot += a[i];
    if (target > tot) return 0;
    uint64_t words = target / 64 + 1;
    uint64_t *bs = calloc(words, 8);
    if (!bs) { fprintf(stderr, "oom bs\n"); exit(2); }
    bs[0] = 1;                                   /* sum 0 reachable */
    for (int i = 0; i < n; i++) {
        uint64_t v = a[i];
        if (v > target) continue;
        uint64_t wsh = v / 64, bsh = v % 64;      /* bs |= bs << v */
        if (bsh == 0) {
            for (int64_t w = words - 1; w >= (int64_t)wsh; w--) bs[w] |= bs[w - wsh];
        } else {
            for (int64_t w = words - 1; w >= (int64_t)wsh; w--) {
                uint64_t hi = bs[w - wsh] << bsh;
                uint64_t lo = (w - wsh >= 1) ? (bs[w - wsh - 1] >> (64 - bsh)) : 0;
                bs[w] |= hi | lo;
            }
        }
    }
    int r = (bs[target / 64] >> (target % 64)) & 1;
    free(bs); return r;
}
#endif
