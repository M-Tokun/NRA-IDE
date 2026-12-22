/* Same code, two regimes: measures whether (depth, partial-sum) folding fires.
   Methods: A (bound only) / B (A+residue) / C (A+fold) / BC (A+residue+fold)
            brute (2^n reference) / mitm (2^(n/2) reference)
   Instance: elements uniform in [1, maxval], target = total/2 (Muse's rule).   */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <sys/resource.h>

static uint64_t sm64(uint64_t *s) {
    uint64_t z = (*s += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static int N, M_MOD; static uint64_t A[64], SUF[65], TARGET;
static uint64_t nodes, *REACH; static int RW;          /* residue table */
static int use_res, use_fold, use_bound = 1;

/* ---- growable open-addressing memo: key (depth,cur) -> subtree count ---- */
typedef struct { uint64_t cur, val; uint32_t dep; uint8_t used; } Slot;
static Slot *memo; static uint64_t mcap, mcount;
static void memo_init(void){ mcap = 1u<<16; mcount = 0; memo = calloc(mcap, sizeof(Slot)); }
static void memo_put(uint32_t d, uint64_t c, uint64_t v);
static void memo_grow(void){
    Slot *old = memo; uint64_t oc = mcap;
    mcap <<= 1; memo = calloc(mcap, sizeof(Slot)); mcount = 0;
    for (uint64_t i = 0; i < oc; i++) if (old[i].used) memo_put(old[i].dep, old[i].cur, old[i].val);
    free(old);
}
static inline uint64_t mhash(uint32_t d, uint64_t c){
    uint64_t h = c * 0x9E3779B97F4A7C15ULL ^ ((uint64_t)d * 0xBF58476D1CE4E5B9ULL);
    h ^= h >> 29; h *= 0x94D049BB133111EBULL; return h ^ (h >> 32);
}
static void memo_put(uint32_t d, uint64_t c, uint64_t v){
    if ((mcount + 1) * 10 > mcap * 7) memo_grow();          /* load factor 0.7 */
    uint64_t i = mhash(d,c) & (mcap-1);
    while (memo[i].used) { if (memo[i].dep==d && memo[i].cur==c) { memo[i].val=v; return; }
                           i = (i+1) & (mcap-1); }
    memo[i].used=1; memo[i].dep=d; memo[i].cur=c; memo[i].val=v; mcount++;
}
static int memo_get(uint32_t d, uint64_t c, uint64_t *out){
    uint64_t i = mhash(d,c) & (mcap-1);
    while (memo[i].used) { if (memo[i].dep==d && memo[i].cur==c) { *out=memo[i].val; return 1; }
                           i = (i+1) & (mcap-1); }
    return 0;
}
/* ---- the DFS ---- */
static uint64_t dfs(int i, uint64_t cur){
    nodes++;
    if (use_bound && cur == TARGET) return 1;     /* all elements >= 1 */
    if (i == N) return cur == TARGET;
    if (use_bound) { if (cur > TARGET) return 0;
                     if (cur + SUF[i] < TARGET) return 0; }
    if (use_res) { uint64_t r = (TARGET - cur) % (uint64_t)M_MOD;
        if (!((REACH[(uint64_t)i*RW + (r>>6)] >> (r & 63)) & 1ULL)) return 0; }
    uint64_t v;
    if (use_fold && memo_get((uint32_t)i, cur, &v)) return v;
    v = dfs(i+1, cur + A[i]) + dfs(i+1, cur);
    if (use_fold) memo_put((uint32_t)i, cur, v);
    return v;
}
static int cmp64(const void*x,const void*y){uint64_t a=*(const uint64_t*)x,b=*(const uint64_t*)y;return (a>b)-(a<b);}
static uint64_t mitm_count(void){
    int nl=N/2,nr=N-nl; uint64_t NL=1ULL<<nl,NR=1ULL<<nr;
    uint64_t *L=malloc(NL*8),*R=malloc(NR*8); L[0]=0;
    for(uint64_t i=1;i<NL;i++){int b=63-__builtin_clzll(i);L[i]=L[i^(1ULL<<b)]+A[b];}
    R[0]=0; for(uint64_t i=1;i<NR;i++){int b=63-__builtin_clzll(i);R[i]=R[i^(1ULL<<b)]+A[nl+b];}
    qsort(R,NR,8,cmp64); uint64_t c=0;
    for(uint64_t i=0;i<NL;i++){ if(L[i]>TARGET)continue; uint64_t need=TARGET-L[i],lo=0,hi=NR;
        while(lo<hi){uint64_t m=lo+(hi-lo)/2; if(R[m]<need)lo=m+1; else hi=m;} uint64_t s=lo; hi=NR;
        while(lo<hi){uint64_t m=lo+(hi-lo)/2; if(R[m]<=need)lo=m+1; else hi=m;} c+=lo-s; }
    free(L);free(R); return c;
}
/* plain pseudo-polynomial DP: O(n*TARGET), no search at all */
static uint64_t dp_count(void){
    uint64_t *dp = calloc(TARGET+1, 8);
    if(!dp){fprintf(stderr,"oom dp\n");exit(2);}
    dp[0]=1;
    for(int i=0;i<N;i++){ uint64_t v=A[i]; if(v>TARGET) continue;
        for(uint64_t s=TARGET;s>=v;s--) dp[s]+=dp[s-v]; }
    uint64_t r=dp[TARGET]; free(dp); return r;
}
static uint64_t brute_count(void){
    uint64_t c=(TARGET==0),sum=0,tot=1ULL<<N;
    for(uint64_t i=1;i<tot;i++){int b=__builtin_ctzll(i);uint64_t p=(i-1)^((i-1)>>1);
        if(p&(1ULL<<b))sum-=A[b];else sum+=A[b]; if(sum==TARGET)c++;}
    return c;
}
int main(int argc,char**argv){
    if(argc<6){fprintf(stderr,"usage: fold seed n maxval method M\n");return 1;}
    uint64_t seed=strtoull(argv[1],0,10); N=atoi(argv[2]);
    uint64_t maxval=strtoull(argv[3],0,10); const char*meth=argv[4]; M_MOD=atoi(argv[5]);
    uint64_t s=seed, tot=0;
    for(int i=0;i<N;i++){A[i]=sm64(&s)%maxval+1; tot+=A[i];}
    TARGET=tot/2;
    SUF[N]=0; for(int i=N-1;i>=0;i--) SUF[i]=SUF[i+1]+A[i];

    if (!strcmp(meth,"none")) use_bound = 0;
    use_res = (!strcmp(meth,"B")||!strcmp(meth,"BC"));
    use_fold= (!strcmp(meth,"C")||!strcmp(meth,"BC"));
    if(use_res){ RW=(M_MOD+63)/64; REACH=calloc((size_t)(N+1)*RW,8);
        REACH[(uint64_t)N*RW]=1ULL;                      /* residue 0 reachable */
        for(int i=N-1;i>=0;i--){ uint64_t sh=A[i]%(uint64_t)M_MOD;
            for(int b=0;b<M_MOD;b++){
                if((REACH[(uint64_t)(i+1)*RW+(b>>6)]>>(b&63))&1ULL){
                    REACH[(uint64_t)i*RW+(b>>6)] |= 1ULL<<(b&63);
                    int nb=(int)((b+sh)%(uint64_t)M_MOD);
                    REACH[(uint64_t)i*RW+(nb>>6)] |= 1ULL<<(nb&63); } } } }
    if(use_fold) memo_init();

    struct timespec t0,t1; clock_gettime(CLOCK_MONOTONIC,&t0);
    uint64_t found;
    if(!strcmp(meth,"brute")) found=brute_count();
    else if(!strcmp(meth,"mitm")) found=mitm_count();
    else if(!strcmp(meth,"dp")) found=dp_count();
    else found=dfs(0,0);
    clock_gettime(CLOCK_MONOTONIC,&t1);
    struct rusage ru; getrusage(RUSAGE_SELF,&ru);
    printf("seed=%llu n=%d maxval=%llu method=%s M=%d found=%llu nodes=%llu states=%llu time=%.6f maxrss_kb=%ld\n",
        (unsigned long long)seed,N,(unsigned long long)maxval,meth,M_MOD,
        (unsigned long long)found,(unsigned long long)nodes,(unsigned long long)mcount,
        (t1.tv_sec-t0.tv_sec)+(t1.tv_nsec-t0.tv_nsec)*1e-9, ru.ru_maxrss);
    return 0;
}
