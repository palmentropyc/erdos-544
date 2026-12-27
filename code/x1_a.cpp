// Theorem 4, program A.  Is there a rule (X1,Y,Phi) with step t and gain |Y|-|X1| = g ?
// X1 = 4-cycle 0-1-2-3 plus vertex 4 adjacent to 0; Phi is defined on all its 11 non-empty independent sets.
// If yes, applying it to a triangle-free host G0 on 8 vertices with alpha = 3 gives a triangle-free graph H on 8+g vertices with
// alpha <= 3+t, containing G0-X1, with Y = H-(G0-X1); so it is enough to look at every H in the complete catalogue.
// usage: x1_a hosts.g6 hostindex t catalogue start step       (graph6, catalogue on stdin if "-")
// Encoding: capture variables; condition (A) for an independent L is added when a model violates it.
#include "cadical.hpp"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned int u32; typedef vector<int> VI;
static bool g6(const char*s,vector<u32>&A){ int n=s[0]-63; if(n<1||n>32) return false; A.assign(n,0); int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++) if((s[1+k/6]-63)>>(5-k%6)&1){A[i]|=1u<<j;A[j]|=1u<<i;} return true; }
static u32 AX[5]; static int alX[32];
int main(int c,char**v){
  if(c<7) return 2; int E[5][2]={{0,1},{1,2},{2,3},{0,3},{0,4}}; for(auto&e:E){AX[e[0]]|=1u<<e[1];AX[e[1]]|=1u<<e[0];}
  for(u32 m=1;m<32;m++){int w=31-__builtin_clz(m); alX[m]=max(alX[m&~(1u<<w)],1+alX[m&~(1u<<w)&~AX[w]]);}
  VI T; for(u32 m=1;m<32;m++) if(alX[m]==__builtin_popcount(m)) T.push_back(m); int nT=T.size();
  int hi=atoi(v[2]),t=atoi(v[3]),st=atoi(v[5]),sp=atoi(v[6]); char buf[256]; vector<u32> G;
  FILE*f=fopen(v[1],"r"); for(int i=0;i<=hi;i++) if(!fgets(buf,256,f)) return 2; fclose(f); g6(buf,G); int N=G.size(); VI x(5,-1),z;
  // first induced copy of X1 in the host
  { bool ok=false; VI p; auto rec=[&](auto&self)->void{ if(ok)return; int i=p.size(); if(i==5){x=p;ok=true;return;} for(int a=0;a<N&&!ok;a++){ if(count(p.begin(),p.end(),a))continue; bool g=true; for(int j=0;j<i;j++) if((G[a]>>p[j]&1)!=(AX[i]>>j&1)) g=false; if(g){p.push_back(a);self(self);p.pop_back();} } }; rec(rec); if(!ok) return 2; }
  for(int a=0;a<N;a++) if(!count(x.begin(),x.end(),a)) z.push_back(a); int r=z.size(); VI tr(r); for(int i=0;i<r;i++){u32 m=0;for(int j=0;j<5;j++)if(G[z[i]]>>x[j]&1)m|=1u<<j;tr[i]=m;}
  printf("host %d vertices, traces of the outside vertices:",N); for(int m:tr)printf(" %d",m); puts("");
  FILE*fc=strcmp(v[4],"-")?fopen(v[4],"r"):stdin; long gi=0,done=0,cand=0,sat=0,uns=0; vector<u32> H;
  for(;fgets(buf,256,fc);gi++){ if(gi%sp!=st) continue; g6(buf,H); int n=H.size(); u32 all=n==32?~0u:(1u<<n)-1; done++;
    vector<u32> ind; { vector<pair<u32,u32>> s={{0,all}}; while(!s.empty()){auto [L,q]=s.back();s.pop_back(); if(__builtin_popcount(L)>t)ind.push_back(L); for(u32 w=q;w;w&=w-1){int a=__builtin_ctz(w); s.push_back({L|1u<<a,q&~((2u<<a)-1)&~H[a]});}} }
    VI h; auto rec=[&](auto&self)->void{ int i=h.size(); if(i<r){ for(int a=0;a<n;a++){ if(count(h.begin(),h.end(),a))continue; bool g=true; for(int j=0;j<i;j++) if((H[a]>>h[j]&1)!=(G[z[i]]>>z[j]&1)) g=false; if(g){h.push_back(a);self(self);h.pop_back();} } return; }
      u32 Y=all; for(int a:h)Y&=~(1u<<a); vector<u32> fix(32,0); vector<char> kn(32,0);
      for(int i=0;i<r;i++) if(tr[i]){ u32 q=H[h[i]]&Y; if(kn[tr[i]]&&fix[tr[i]]!=q) return; kn[tr[i]]=1; fix[tr[i]]=q; } else if(H[h[i]]&Y) return;
      for(int a:T)for(int b:T) if(kn[a]&&kn[b]&&!(a&b)&&(fix[a]&fix[b])) return;
      vector<u32> iy; for(u32 L:ind) if(!(L&~Y)) iy.push_back(L);
      auto bad=[&](u32 L,const vector<u32>&P,u32&C){ u32 U=0; for(int s=0;s<nT;s++) if(!(P[s]&L)) U|=T[s]; C=31&~U; return alX[C]+t<__builtin_popcount(L); };
      { vector<u32> P(nT); for(int s=0;s<nT;s++) P[s]=kn[T[s]]?fix[T[s]]:~0u; u32 C; for(u32 L:iy) if(bad(L,P,C)) return; }        // known traces alone violate (A)
      cand++; CaDiCaL::Solver S; S.set("quiet",1); int nv=nT*n; auto ph=[&](int s,int y){return s*n+y+1;}; auto add=[&](const VI&k){for(int l:k)S.add(l);S.add(0);};
      for(int s=0;s<nT;s++)for(int y=0;y<n;y++) if(!(Y>>y&1)) add({-ph(s,y)}); else if(kn[T[s]]) add({fix[T[s]]>>y&1?ph(s,y):-ph(s,y)});
      for(int s=0;s<nT;s++)for(int a=0;a<n;a++)for(int b=a+1;b<n;b++) if((Y>>a&1)&&(Y>>b&1)&&(H[a]>>b&1)) add({-ph(s,a),-ph(s,b)});
      for(int s=0;s<nT;s++)for(int q=s+1;q<nT;q++) if(!(T[s]&T[q])) for(int y=0;y<n;y++) if(Y>>y&1) add({-ph(s,y),-ph(q,y)});
      map<pair<u32,int>,int> cap; auto cv=[&](u32 L,int a){ auto it=cap.find({L,a}); if(it!=cap.end()) return it->second; int k=++nv; cap[{L,a}]=k; for(int s=0;s<nT;s++) if(T[s]>>a&1){ VI cl={-k}; for(u32 w=L;w;w&=w-1) cl.push_back(ph(s,__builtin_ctz(w))); add(cl);} return k; };
      auto addL=[&](u32 L,u32 C){ int need=__builtin_popcount(L)-t; for(int a=0;a<5;a++) if(!(C>>a&1)&&alX[C|1u<<a]<need) C|=1u<<a; VI cl; for(int a=0;a<5;a++) if(!(C>>a&1)) cl.push_back(cv(L,a)); add(cl); };
      while(true){ int q=S.solve(); if(q==20){uns++;return;} vector<u32> P(nT,0); for(int s=0;s<nT;s++)for(int y=0;y<n;y++) if(S.val(ph(s,y))>0) P[s]|=1u<<y; int k=0; vector<pair<u32,u32>> todo; for(u32 L:iy){u32 C; if(bad(L,P,C)){todo.push_back({L,C}); if(++k>=200)break;}} for(auto&p:todo) addL(p.first,p.second);
        if(!k){ sat++; if(sat==1){ printf("RULE in catalogue graph %ld, Y = all but",gi); for(int a:h)printf(" %d",a); puts(""); for(int s=0;s<nT;s++){printf("  Phi(%d) =",T[s]);for(int y=0;y<n;y++)if(P[s]>>y&1)printf(" %d",y);puts("");} } return; } }
    }; rec(rec); }
  printf("t=%d graphs %ld candidates %ld rules %ld refuted %ld\n",t,done,cand,sat,uns); return sat?10:20; }
