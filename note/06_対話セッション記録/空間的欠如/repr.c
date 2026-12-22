/* Depth-1 representation merge (HGJ mechanism, verifiable minimal form).
   Solution x of weight w with a.x = T is written x = y + z, |y|=|z|=w/2,
   disjoint supports.  A weight-w solution has R = C(w,w/2) representations.
   With a random r and modulus M we keep only y with a.y = r (mod M).
   This is NOT a speed test: one trial costs C(n,w/2) >> 2^n/2.            */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t sm64(uint64_t *s){ uint64_t z=(*s+=0x9E3779B97F4A7C15ULL);
    z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31); }
static int N, W; static uint64_t A[64], TARGET;
static uint64_t binom(int n,int k){ if(k<0||k>n) return 0; uint64_t r=1;
    if(k>n-k)k=n-k; for(int i=1;i<=k;i++){ r=r*(uint64_t)(n-k+i)/(uint64_t)i; } return r; }
static inline uint64_t msum(uint64_t m){ uint64_t s=0; while(m){ int b=__builtin_ctzll(m); s+=A[b]; m&=m-1; } return s; }

typedef struct { uint64_t mask, sum; } Ent;
static Ent *LY,*LZ; static uint64_t nly,nlz;

/* enumerate weight-k masks over n bits, keep those with sum == res (mod M) */
static uint64_t build(Ent *out, int k, uint64_t res, uint64_t M){
    uint64_t cnt=0, m=(k? (1ULL<<k)-1 : 0), lim=1ULL<<N;
    if(k==0){ if(0%M==res){ out[0].mask=0; out[0].sum=0; return 1;} return 0; }
    while(m < lim){
        uint64_t s=msum(m);
        if(s % M == res){ out[cnt].mask=m; out[cnt].sum=s; cnt++; }
        uint64_t c=m&-m, r2=m+c; m = r2 | (((m^r2)>>2)/c);
        if(m==0) break;
    }
    return cnt;
}
/* exact count of weight-W solutions, by exhaustive enumeration */
static uint64_t true_count(void){
    uint64_t cnt=0, m=(W? (1ULL<<W)-1 : 0), lim=1ULL<<N;
    if(W==0) return TARGET==0;
    while(m<lim){ if(msum(m)==TARGET) cnt++;
        uint64_t c=m&-m,r2=m+c; m=r2|(((m^r2)>>2)/c); if(m==0)break; }
    return cnt;
}
int main(int argc,char**argv){
    if(argc<6){fprintf(stderr,"usage: repr seed n w trials mdiv\n");return 1;}
    uint64_t seed=strtoull(argv[1],0,10); N=atoi(argv[2]); W=atoi(argv[3]);
    int trials=atoi(argv[4]); double mdiv=atof(argv[5]);   /* M = R / mdiv */
    uint64_t s=seed, tot=0;
    for(int i=0;i<N;i++){ A[i]=sm64(&s)%1000000ULL+1; tot+=A[i]; }
    TARGET=tot/2;
    uint64_t R=binom(W,W/2);
    uint64_t M=(uint64_t)(R/mdiv); if(M<1)M=1;
    uint64_t cap=binom(N,W/2)+8;
    LY=malloc(cap*sizeof(Ent)); LZ=malloc(cap*sizeof(Ent));
    if(!LY||!LZ){fprintf(stderr,"oom\n");return 2;}

    uint64_t truth=true_count();
    /* set of true solution masks, for false-positive checking */
    uint64_t fp=0, ever=0, per_trial_hit=0, lysum=0;
    uint64_t rs=seed*7919ULL+13;
    for(int t=0;t<trials;t++){
        uint64_t r=sm64(&rs)%M;
        nly=build(LY,W/2,r,M);
        nlz=build(LZ,W-W/2,(TARGET%M+M-r%M)%M,M);
        lysum+=nly;
        uint64_t hit=0;
        for(uint64_t i=0;i<nly;i++) for(uint64_t j=0;j<nlz;j++){
            if(LY[i].mask & LZ[j].mask) continue;
            if(LY[i].sum + LZ[j].sum != TARGET) continue;
            uint64_t x=LY[i].mask|LZ[j].mask;
            if(__builtin_popcountll(x)!=W || msum(x)!=TARGET) { fp++; continue; }
            hit++;
        }
        if(hit) per_trial_hit++;
        if(hit) ever=1;
    }
    printf("seed=%llu n=%d w=%d R=%llu M=%llu truth=%llu trials=%d hit_trials=%llu ever=%llu fp=%llu avg_ly=%.1f\n",
        (unsigned long long)seed,N,W,(unsigned long long)R,(unsigned long long)M,
        (unsigned long long)truth,trials,(unsigned long long)per_trial_hit,
        (unsigned long long)ever,(unsigned long long)fp,(double)lysum/trials);
    return 0;
}
