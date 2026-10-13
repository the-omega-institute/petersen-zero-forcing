/* Independent finite checks for the preprint, standard C99, one thread.
 * Compile: cc -O2 -std=c99 -Wall -Wextra check_k3.c -o check_k3
 * Run: ./check_k3
 * No Lean or SAT solver is invoked. */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>

static int pc(uint32_t x) { int c=0; while(x) { x&=x-1; ++c; } return c; }
static uint32_t nbr[28];
static void graph(int n) {
    for(int i=0;i<n;++i) {
        nbr[i]=(1u<<((i+n-1)%n))|(1u<<((i+1)%n))|(1u<<(n+i));
        nbr[n+i]=(1u<<i)|(1u<<(n+(i+n-3)%n))|(1u<<(n+(i+3)%n));
    }
}
static uint32_t closure(uint32_t b,int n) {
    uint32_t old;
    do { old=b; for(int v=0;v<2*n;++v) if(b&(1u<<v)) {
        uint32_t w=nbr[v]&~b;
        if(w && !(w&(w-1))) b|=w;
    } } while(old!=b);
    return b;
}
static uint32_t next(uint32_t x) {
    uint32_t a=x&-x,b=x+a; return b|(((x^b)/a)>>2);
}
static void exact(int n,int z) {
    graph(n); uint32_t end=1u<<(2*n),full=end-1,witness=0;
    unsigned long long checked=0;
    for(uint32_t s=(1u<<(z-1))-1;s<end;s=next(s)) {
        assert(closure(s,n)!=full); ++checked;
    }
    for(uint32_t s=(1u<<z)-1;s<end;s=next(s))
        if(closure(s,n)==full) { witness=s; break; }
    assert(witness); printf("PASS k3 n=%d Z=%d lower_candidates=%llu witness=",n,z,checked);
    for(int v=0;v<2*n;++v) if(witness&(1u<<v)) printf("%c%d ",v<n?'u':'v',v%n);
    putchar('\n');
}
static int h[8], cols[8], occupied[64], scores[5];
static unsigned long long words,high,longwords;
static const int roots[6][8]={
    {6,2,1,2,1,2,0,0},{3,2,1,2,1,2,3,0},{3,3,2,1,2,1,2,0},
    {6,2,1,1,1,1,2,0},{3,2,1,1,1,1,2,3},{3,3,2,1,1,1,1,2}};
static const int lengths[6]={6,7,7,7,8,8};
static int score(int c,int n) {
    for(int i=0;i<n;++i) occupied[i]=0;
    int x=0;
    for(int i=0;i<c;++i) { cols[i]=x; occupied[x]=1; x+=h[i]; }
    assert(x==n);
    for(int j=0;j<5;++j) scores[j]=0;
    for(int i=0;i<c;++i) for(int d=1;d<=3;d+=2) {
        int s=0;
        for(int e=-1;e<=1;e+=2) {
            int a=(cols[i]+e*d+n)%n,b=(cols[i]+e*2*d+n)%n;
            s+=occupied[a]?2:occupied[b]?1:0;
        }
        ++scores[s];
    }
    int remain=10,total=0;
    for(int j=4;j>=0;--j) { int q=scores[j]<remain?scores[j]:remain; total+=j*q; remain-=q; }
    assert(remain==0); return total;
}
static int exceptional(int c) {
    for(int r=0;r<6;++r) if(lengths[r]==c) for(int shift=0;shift<c;++shift) {
        int ok=1; for(int i=0;i<c;++i) if(h[(i+shift)%c]!=roots[r][i]) ok=0;
        if(ok) return 1;
    }
    return 0;
}
static void bounded(int c,int i,int sum) {
    if(i==c) {
        if(sum<14) return;
        ++words;
        if(score(c,sum)>4*c+5) { ++high; assert(sum==14 && exceptional(c)); }
        return;
    }
    for(h[i]=1;h[i]<=7;++h[i]) bounded(c,i+1,sum+h[i]);
}
static void longbase(int c,int i,int sum) {
    if(i==c) { if(sum==14) { ++longwords; assert(score(c,14)<=4*c+5); } return; }
    for(h[i]=(i==0?8:1);h[i]<=14-sum-(c-i-1);++h[i]) longbase(c,i+1,sum+h[i]);
}
static void labels(const int *support,int c,int expected) {
    graph(14); int count=0,minimum=28,total=1;
    for(int i=0;i<c;++i) total*=3;
    for(int a=0;a<total;++a) {
        int t=a; uint32_t x=0,b=0;
        for(int i=0;i<c;++i) {
            int l=t%3; t/=3;
            if(l!=1) x|=1u<<support[i];
            if(l!=0) x|=1u<<(14+support[i]);
        }
        if(pc(x)!=10) continue;
        ++count;
        for(int v=0;v<28;++v) if(x&(1u<<v)) b|=nbr[v];
        int boundary=pc(b&~x); assert(boundary>=8);
        if(boundary<minimum) minimum=boundary;
    }
    assert(count==expected && minimum==8);
    printf("PASS exceptional support c=%d labels=%d min_boundary=%d\n",c,count,minimum);
}
int main(void) {
    const int values[7]={6,6,6,8,7,7,8};
    for(int n=7;n<=13;++n) exact(n,values[n-7]);
    const unsigned long long counts[4]={15550,115939,821827,5763514};
    const int highs[4]={0,6,14,8},longs[4]={15,6,1,0};
    for(int c=5;c<=8;++c) {
        words=high=longwords=0; bounded(c,0,0); longbase(c,0,0);
        assert(words==counts[c-5] && high==(unsigned)highs[c-5] && longwords==(unsigned)longs[c-5]);
        printf("PASS gaps c=%d words=%llu high=%llu long_base=%llu\n",c,words,high,longwords);
    }
    const int supports[4][8]={{0,6,8,9,11,12},{0,3,6,8,9,11,12},
        {0,6,8,9,10,11,12},{0,3,6,8,9,10,11,12}};
    const int sizes[4]={6,7,7,8},counts2[4]={60,560,560,1792};
    /* Verify the six exceptional roots really reduce to the four supports. */
    for(int r=0;r<6;++r) {
        int c=lengths[r],sum=0,found=0; uint32_t s=0;
        for(int i=0;i<c;++i) { s|=1u<<sum; sum+=roots[r][i]; }
        assert(sum==14);
        for(int t=0;t<4;++t) if(sizes[t]==c)
            for(int e=-1;e<=1;e+=2) for(int a=0;a<14;++a) {
                uint32_t image=0;
                for(int j=0;j<c;++j) image|=1u<<((a+e*supports[t][j]+14)%14);
                if(image==s) found=1;
            }
        assert(found);
    }
    for(int t=0;t<4;++t) labels(supports[t],sizes[t],counts2[t]);
    puts("PASS ALL k3 finite predicates and small values");
    return 0;
}
