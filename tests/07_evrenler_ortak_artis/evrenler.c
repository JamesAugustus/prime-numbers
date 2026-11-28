// m'lik evrenler: c_m(k) = k! / prod (k+i)//m !   E_m(n,b) = v_b(c_m(1)...c_m(n)),  d(n) = E - n
// Artimli hesap: k -> k+1'de A += v_q(k), parcalardan tam biri t'den t+1'e cikar: B += v_q(floor((k-1)/m)+1).
// Derleme: gcc -O3 -march=native -fopenmp evrenler.c -o evrenler
// Kosu:    ./evrenler SANIYE  (asama E son saniyeye kadar surer)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <omp.h>
typedef int64_t i64;

static double t0;
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+t.tv_nsec*1e-9; }

typedef struct { i64 n0, eq_first, eq_last, eq_count, fp, bad_first, bad_count, N; } Res;

static int vfull(i64 x, i64 q){ int v=0; while(x%q==0){x/=q;v++;} return v; }

// b'nin asal carpanlari
static int factor(i64 b, i64 *q, int *e){ int r=0; for(i64 p=2;p*p<=b;p++) if(b%p==0){ q[r]=p; e[r]=0; while(b%p==0){b/=p;e[r]++;} r++; } if(b>1){q[r]=b;e[r]=1;r++;} return r; }

static void scan(int m, i64 b, i64 N, Res *R){
  i64 q[16]; int e[16]; int r=factor(b,q,e);
  i64 A[16]={0},B[16]={0},E[16]={0},rk[16]={0},rt[16]={0},vt[16]={0};
  i64 t=1; int jm=0;                       // j = k-1, t = j/m + 1, jm = j mod m
  for(int i=0;i<r;i++){ rt[i]=1%q[i]; vt[i]=0; }
  memset(R,0,sizeof *R); R->N=N; R->n0=-1; R->fp=-1; R->eq_first=-1; R->bad_first=-1;
  for(i64 k=1;k<=N;k++){
    if(k>1){ if(++jm==m){ jm=0; t++; for(int i=0;i<r;i++){ if(++rt[i]==q[i]){ rt[i]=0; vt[i]=1+vfull(t/q[i],q[i]); } else vt[i]=0; } } }
    i64 Eb=INT64_MAX;
    for(int i=0;i<r;i++){
      if(++rk[i]==q[i]){ rk[i]=0; A[i]+=1+vfull(k/q[i],q[i]); }
      B[i]+=vt[i]; E[i]+=A[i]-B[i];
      i64 x=E[i]/e[i]; if(x<Eb) Eb=x;
    }
    i64 d=Eb-k;
    if(d==0){ R->eq_count++; if(R->eq_first<0) R->eq_first=k; R->eq_last=k; }
    if(d>=0 && R->n0<0) R->n0=k;
    if(R->fp<0){ if(d>0) R->fp=k; }
    else if(d<=0){ R->bad_count++; if(R->bad_first<0) R->bad_first=k; }
  }
}

static char *isc; static i64 ISM;
static void sieve(i64 M){ ISM=M; isc=calloc(M+1,1); for(i64 i=2;i<=M;i++) isc[i]=1; for(i64 i=2;i*i<=M;i++) if(isc[i]) for(i64 j=i*i;j<=M;j+=i) isc[j]=0; }

static FILE *out;
static void yaz(const char *s){ fputs(s,out); fflush(out); fputs(s,stdout); fflush(stdout); }

// m >= 4 asal: beklenen n0 = eq = fp-1 = 3p-2, tek esitlik, sonra hep arti; p = 2: esitlik yok, fp = 4
static int m4_uyar(i64 p, Res *R){
  if(p==2) return R->eq_count==0 && R->fp==4 && R->bad_count==0;
  return R->eq_count==1 && R->eq_first==3*p-2 && R->fp==3*p-1 && R->bad_count==0;
}
// m = 3 asal kurali (p >= 5)
static int m3_uyar(i64 p, Res *R){
  if(R->bad_count) return 0;
  if(p%3==2) return R->eq_first==p*p+p-2 && R->eq_last==p*p+2*p-1 && R->eq_count==p+2 && R->fp==p*p+2*p;
  return R->eq_count==0 && R->fp==p*p+(3*p-3)/2;
}

int main(int argc,char**argv){
  double SURE = argc>1? atof(argv[1]) : 14400;
  int test = argc>2 && !strcmp(argv[2],"sina");
  t0=now(); char s[512];
  out=fopen(test?"sina_sonuc.txt":"evrenler_sonuc.txt","w");
  sieve(2000000);
  if(test){ // Python koşusuyla karşılaştırma: m = 3, p < 120
    for(i64 p=2;p<120;p++) if(isc[p]){ Res R; scan(3,p,2*p*p+50,&R);
      snprintf(s,sizeof s,"m=3 p=%lld eq %lld..%lld (%lld) fp %lld bad %lld\n",(long long)p,(long long)R.eq_first,(long long)R.eq_last,(long long)R.eq_count,(long long)R.fp,(long long)R.bad_count); yaz(s); }
    for(int m=4;m<=17;m++){ Res R; scan(m,7,2000,&R); snprintf(s,sizeof s,"m=%d p=7 eq %lld (%lld) fp %lld bad %lld\n",m,(long long)R.eq_first,(long long)R.eq_count,(long long)R.fp,(long long)R.bad_count); yaz(s); }
    return 0;
  }
  snprintf(s,sizeof s,"m'LİK EVRENLER: SONUÇLAR (26 Kasım 2026). Tahminler TAHMIN.txt, program evrenler.c, süre sınırı %.0f s, %d iş parçacığı\n\n",SURE,omp_get_max_threads()); yaz(s);

  // ---- A: m = 4..17, asallar p < 10^4, n <= p^2 (+50) ; m = 11, 13, 17 asallar p < 10^6, n <= 20p
  for(int m=4;m<=17;m++){
    i64 tum=0,uyan=0,ilkbozan=-1;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:tum,uyan)
    for(i64 p=9999;p>=2;p--) if(isc[p]){ Res R; scan(m,p,p*p+50>40?p*p+50:40,&R); tum++; if(m4_uyar(p,&R)) uyan++; else {
      #pragma omp critical
      { if(ilkbozan<0||p<ilkbozan) ilkbozan=p; } } }
    snprintf(s,sizeof s,"A  m = %2d: asal p < 10^4 (%lld asal), n ≤ p² + 50:  M1–M3'e uyan %lld, bozan %lld%s (%.0f s)\n",m,(long long)tum,(long long)uyan,(long long)(tum-uyan),ilkbozan<0?"":" — ilk bozan aşağıda",now()-t0); yaz(s);
    if(ilkbozan>0){ Res R; scan(m,ilkbozan,ilkbozan*ilkbozan+50,&R); snprintf(s,sizeof s,"     bozan p = %lld: eq %lld..%lld (%lld), ilk artı %lld, sonra eksi/sıfır %lld (ilk %lld)\n",(long long)ilkbozan,(long long)R.eq_first,(long long)R.eq_last,(long long)R.eq_count,(long long)R.fp,(long long)R.bad_count,(long long)R.bad_first); yaz(s); }
  }
  int MB[3]={11,13,17};
  for(int j=0;j<3;j++){ int m=MB[j]; i64 tum=0,uyan=0,ilkbozan=-1;
    #pragma omp parallel for schedule(dynamic,64) reduction(+:tum,uyan)
    for(i64 p=2;p<1000000;p++) if(isc[p]){ Res R; scan(m,p,20*p+50,&R); tum++; if(m4_uyar(p,&R)) uyan++; else {
      #pragma omp critical
      { if(ilkbozan<0||p<ilkbozan) ilkbozan=p; } } }
    snprintf(s,sizeof s,"A' m = %2d: asal p < 10^6 (%lld asal), n ≤ 20p:  uyan %lld, bozan %lld%s%lld (%.0f s)\n",m,(long long)tum,(long long)uyan,(long long)(tum-uyan),ilkbozan<0?"":", ilk bozan p = ",ilkbozan<0?0LL:(long long)ilkbozan,now()-t0); yaz(s);
  }
  yaz("\n");

  // ---- B, C: asallık karşılığı. Her b için ok n0 ve n0'da eşitlik var mı
  int MC[4]={3,11,13,17}; i64 BMAX[4]={10000,100000,100000,100000};
  for(int j=0;j<4;j++){ int m=MC[j]; i64 BM=BMAX[j];
    i64 as_es=0,as_top=0,bi_es=0,bi_top=0,bi_ulasmadi=0, ornek[8]; int no=0; i64 bilesik_ilk_esit=-1;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:as_es,as_top,bi_es,bi_top,bi_ulasmadi)
    for(i64 b=BM;b>=2;b--){ i64 N = m==3 ? 4*b*b+100 : 200*b+100; Res R; scan(m,b,N,&R);
      int es = R.n0>0 && R.eq_first==R.n0;
      if(isc[b]){ as_top++; as_es+=es; }
      else { bi_top++; if(R.n0<0) bi_ulasmadi++; if(es){ bi_es++;
        #pragma omp critical
        { if(no<8) ornek[no++]=b; if(bilesik_ilk_esit<0||b<bilesik_ilk_esit) bilesik_ilk_esit=b; } } } }
    snprintf(s,sizeof s,"%s m = %2d, 2 ≤ b ≤ %lld: asal %lld, okta eşitlik %lld | bileşik %lld, okta eşitlik %lld, ok %s içinde düşmeyen %lld (%.0f s)\n",
      m==3?"C ":"B ",m,(long long)BM,(long long)as_top,(long long)as_es,(long long)bi_top,(long long)bi_es,m==3?"4b²":"200b",(long long)bi_ulasmadi,now()-t0); yaz(s);
    if(bi_es){ snprintf(s,sizeof s,"     eşitlikle düşen bileşik: en küçüğü %lld; örnekler",(long long)bilesik_ilk_esit); yaz(s); for(int i=0;i<no;i++){ snprintf(s,sizeof s," %lld",(long long)ornek[i]); yaz(s);} yaz("\n"); }
  }
  // küçük bileşikler tablosu (m = 3 ve 11)
  for(int j=0;j<2;j++){ int m=j?11:3; snprintf(s,sizeof s,"   m = %d, küçük b:",m); yaz(s);
    for(i64 b=2;b<=40;b++){ Res R; scan(m,b,m==3?4*b*b+100:200*b+100,&R); snprintf(s,sizeof s," %lld:%lld%s",(long long)b,(long long)R.n0,(R.n0>0&&R.eq_first==R.n0)?"=":"+"); yaz(s);} yaz("\n"); }
  yaz("   (b:n0= → okta eşitlik; b:n0+ → üs n0'da n'yi aşıyor)\n\n");

  // ---- D: m = 3 asallar p < 3000, n ≤ p^3
  { i64 tum=0,uyan=0,ilkbozan=-1;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:tum,uyan)
    for(i64 p=2999;p>=5;p--) if(isc[p]){ Res R; scan(3,p,p*p*p,&R); tum++; if(m3_uyar(p,&R)) uyan++; else {
      #pragma omp critical
      { if(ilkbozan<0||p<ilkbozan) ilkbozan=p; } } }
    snprintf(s,sizeof s,"D  m = 3: asal 5 ≤ p < 3000 (%lld asal), n ≤ p³:  M6 kuralına uyan %lld, bozan %lld%s%lld (%.0f s)\n",(long long)tum,(long long)uyan,(long long)(tum-uyan),ilkbozan<0?"":", ilk bozan p = ",ilkbozan<0?0LL:(long long)ilkbozan,now()-t0); yaz(s); }

  // ---- E: m = 3 asallar, n ≤ 2p^2, süre bitene kadar (bloklar halinde artan p)
  { i64 lo=5, tum=0, uyan=0, ilkbozan=-1, blok=2000; i64 tam=0;
    while(lo<2000000 && now()-t0 < SURE){
      i64 hi=lo+blok; if(hi>2000000) hi=2000000;
      double kalan=SURE-(now()-t0);
      i64 bt=0,bu=0;
      #pragma omp parallel for schedule(dynamic,1) reduction(+:bt,bu)
      for(i64 p=hi-1;p>=lo;p--) if(isc[p]){ Res R; scan(3,p,2*p*p,&R); bt++; if(m3_uyar(p,&R)) bu++; else {
        #pragma omp critical
        { if(ilkbozan<0||p<ilkbozan) ilkbozan=p; } } }
      tum+=bt; uyan+=bu; tam=hi; lo=hi;
      FILE *ilr=fopen("ilerleme.txt","w"); fprintf(ilr,"E: p < %lld bitti, %lld asal, bozan %lld, %.0f s, kalan %.0f s\n",(long long)tam,(long long)tum,(long long)(tum-uyan),now()-t0,kalan); fclose(ilr);
      (void)kalan;
    }
    snprintf(s,sizeof s,"E  m = 3: asal 5 ≤ p < %lld (%lld asal), n ≤ 2p²:  M6 kuralına uyan %lld, bozan %lld%s%lld (%.0f s)\n",(long long)tam,(long long)tum,(long long)uyan,(long long)(tum-uyan),ilkbozan<0?"":", ilk bozan p = ",ilkbozan<0?0LL:(long long)ilkbozan,now()-t0); yaz(s); }
  snprintf(s,sizeof s,"\nsüre %.0f s\n",now()-t0); yaz(s);
  return 0;
}
