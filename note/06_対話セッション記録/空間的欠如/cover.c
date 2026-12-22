/* For a known weight-w solution x, enumerate its R = C(w,w/2) representations
   y (choose w/2 of x's ones) and count how many DISTINCT residues a.y mod M
   they cover.  Independent-uniform residues would cover M(1-e^{-R/M}) ~ 0.632M
   when M = R.  More coverage => lower miss rate than the heuristic predicts.  */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
static uint64_t sm64(uint64_t*s){uint64_t z=(*s+=0x9E3779B97F4A7C15ULL);
 z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static int N,W; static uint64_t A[64],TARGET;
static uint64_t binom(int n,int k){if(k<0||k>n)return 0;uint64_t r=1;if(k>n-k)k=n-k;
 for(int i=1;i<=k;i++)r=r*(uint64_t)(n-k+i)/(uint64_t)i;return r;}
static inline uint64_t msum(uint64_t m){uint64_t s=0;while(m){int b=__builtin_ctzll(m);s+=A[b];m&=m-1;}return s;}
int main(int argc,char**argv){
    uint64_t seed=strtoull(argv[1],0,10); N=atoi(argv[2]); W=atoi(argv[3]);
    uint64_t s=seed,tot=0;
    for(int i=0;i<N;i++){A[i]=sm64(&s)%1000000ULL+1;tot+=A[i];}
    TARGET=tot/2;
    /* find one weight-W solution */
    uint64_t sol=0,m=(1ULL<<W)-1,lim=1ULL<<N;
    while(m<lim){ if(msum(m)==TARGET){sol=m;break;}
        uint64_t c=m&-m,r2=m+c;m=r2|(((m^r2)>>2)/c);if(m==0)break;}
    if(!sol){printf("seed=%llu n=%d w=%d no_solution\n",(unsigned long long)seed,N,W);return 0;}
    int idx[64],k=0; uint64_t t=sol; while(t){idx[k++]=__builtin_ctzll(t);t&=t-1;}
    uint64_t R=binom(W,W/2), M=R;
    char *seen=calloc(M,1); uint64_t distinct=0;
    /* enumerate subsets of the solution's ones of size W/2 */
    uint64_t sm=(1ULL<<(W/2))-1, slim=1ULL<<W;
    while(sm<slim){
        uint64_t y=0,tmp=sm; while(tmp){int b=__builtin_ctzll(tmp); y|=1ULL<<idx[b]; tmp&=tmp-1;}
        uint64_t r=msum(y)%M; if(!seen[r]){seen[r]=1;distinct++;}
        uint64_t c=sm&-sm,r2=sm+c; sm=r2|(((sm^r2)>>2)/c); if(sm==0)break;
    }
    printf("seed=%llu n=%d w=%d R=%llu M=%llu distinct=%llu coverage=%.4f iid_expect=%.4f\n",
        (unsigned long long)seed,N,W,(unsigned long long)R,(unsigned long long)M,
        (unsigned long long)distinct,(double)distinct/M, 1.0-1.0/2.718281828);
    free(seen); return 0;
}
