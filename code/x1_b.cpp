// Theorem 4, program B (written separately from x1_a.cpp; it shares no code with it and uses no auxiliary variables).
// Same question: rules for X1 = {c0,c1,c2,c3 a 4-cycle, p pendant at c0} with step t, all 11 traces.
// Variables f[S][y] = "y in Phi(S)".  For an independent set L of Y and a family F of traces with alpha(X1 - union F) < |L| - t,
// condition (A) forbids that L avoids every Phi(S), S in F:  OR_{S in F, y in L} f[S][y].  Minimal families F
// suffice.  A clause is added when a model violates it.
// usage: x1_b hosts.g6 hostindex t start step < catalogue.g6
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <fstream>
#include <functional>
#include <string>
#include <vector>
#include "cadical.hpp"
using std::vector; using std::string; using Set=std::bitset<32>;
struct Graph{ int n; vector<vector<bool>> a; explicit Graph(const string&s){ n=s[0]-63; a.assign(n,vector<bool>(n)); size_t bit=0; for(int j=1;j<n;++j) for(int i=0;i<j;++i,++bit){ int w=s[1+bit/6]-63; bool e=w&(32>>(bit%6)); a[i][j]=a[j][i]=e; } }
  int alpha(const vector<int>&v)const{ int best=0; vector<int> cur; go(v,0,cur,best); return best; }
  void go(const vector<int>&v,size_t i,vector<int>&cur,int&best)const{ best=std::max<int>(best,cur.size()); for(;i<v.size();++i){ bool ok=true; for(int u:cur) if(a[u][v[i]]) ok=false; if(ok){cur.push_back(v[i]); go(v,i+1,cur,best); cur.pop_back();} } } };
static const string X1code=[]{ // graph6 of X1 built from its edge list
  bool e[5][5]={}; for(auto p:std::array<std::array<int,2>,5>{{{0,1},{1,2},{2,3},{3,0},{0,4}}}) e[p[0]][p[1]]=e[p[1]][p[0]]=true; string s(1,char(63+5)); int w=0,k=0; for(int j=1;j<5;++j)for(int i=0;i<j;++i){ w=2*w+e[i][j]; if(++k%6==0){s+=char(63+w);w=0;} } while(k%6){w*=2;++k;if(k%6==0)s+=char(63+w);} return s; }();
int main(int argc,char**argv){
  if(argc!=6){ std::cerr<<"arguments\n"; return 2; } const int t=std::stoi(argv[3]); const long start=std::stol(argv[4]),step=std::stol(argv[5]); Graph X(X1code);
  auto rest=[&](int covered){ vector<int> r; for(int x=0;x<5;++x) if(!(covered>>x&1)) r.push_back(x); return X.alpha(r); };
  vector<int> tr; for(int m=1;m<32;++m){ vector<int> v; for(int x=0;x<5;++x) if(m>>x&1) v.push_back(x); if(X.alpha(v)==(int)v.size()) tr.push_back(m); } const int K=tr.size(); if(K!=11) return 3;
  // low[d] = minimal families of traces (bit masks over tr) after whose removal alpha is < d
  vector<vector<int>> low(5); for(int d=1;d<=4;++d){ vector<int> c; for(int F=0;F<(1<<K);++F){ int u=0; for(int i=0;i<K;++i) if(F>>i&1) u|=tr[i]; if(rest(u)<d) c.push_back(F); } std::sort(c.begin(),c.end(),[](int p,int q){return __builtin_popcount(p)<__builtin_popcount(q);}); for(int F:c){ bool mn=true; for(int M:low[d]) if((F&M)==M){mn=false;break;} if(mn) low[d].push_back(F); } }
  std::ifstream hf(argv[1]); string line; for(int i=0;i<=std::stoi(argv[2]);++i) std::getline(hf,line); Graph G(line);
  // an induced copy of X1 in the host: last one in lexicographic order
  vector<int> emb; { std::array<int,5> p; for(p[0]=G.n-1;p[0]>=0&&emb.empty();--p[0])for(p[1]=G.n-1;p[1]>=0&&emb.empty();--p[1])for(p[2]=G.n-1;p[2]>=0&&emb.empty();--p[2])for(p[3]=G.n-1;p[3]>=0&&emb.empty();--p[3])for(p[4]=G.n-1;p[4]>=0&&emb.empty();--p[4]){ bool ok=true; for(int i=0;i<5;++i)for(int j=0;j<i;++j) if(p[i]==p[j]||G.a[p[i]][p[j]]!=X.a[i][j]) ok=false; if(ok) emb.assign(p.begin(),p.end()); } } if(emb.empty()) return 4;
  vector<int> out; for(int v=0;v<G.n;++v) if(std::find(emb.begin(),emb.end(),v)==emb.end()) out.push_back(v); vector<int> trace; for(int v:out){ int m=0; for(int x=0;x<5;++x) if(G.a[v][emb[x]]) m|=1<<x; trace.push_back(m); }
  std::cout<<"host traces"; for(int m:trace) std::cout<<' '<<m; std::cout<<std::endl; const int R=out.size(); long idx=-1,graphs=0,cand=0,yes=0,no=0;
  while(std::getline(std::cin,line)){ if(++idx%step!=start) continue; ++graphs; Graph H(line); const int n=H.n; vector<int> pos(R,0);
    // all R-tuples by counting in base n
    vector<int> stack; std::function<void()> place=[&]{
      int i=stack.size(); if(i<R){ for(int v=0;v<n;++v){ bool ok=true; for(int j=0;j<i&&ok;++j) ok= v!=stack[j] && H.a[v][stack[j]]==G.a[out[i]][out[j]]; if(ok){ stack.push_back(v); place(); stack.pop_back(); } } return; }
      vector<int> Y; for(int v=0;v<n;++v) if(std::find(stack.begin(),stack.end(),v)==stack.end()) Y.push_back(v); const int q=Y.size();
      vector<vector<int>> val(K,vector<int>(q,0)); // 0 unknown, 1 in, -1 out
      for(int i=0;i<R;++i){ int k=std::find(tr.begin(),tr.end(),trace[i])-tr.begin(); for(int y=0;y<q;++y){ int b=H.a[stack[i]][Y[y]]?1:-1; if(k==K){ if(b==1) return; continue; } if(val[k][y]&&val[k][y]!=b) return; val[k][y]=b; } }
      for(int k=0;k<K;++k)for(int l=0;l<k;++l) if(!(tr[k]&tr[l])) for(int y=0;y<q;++y) if(val[k][y]==1&&val[l][y]==1) return;
      // quick test with the known traces: alpha(Y - known sets) <= alpha(X - known traces) + t
      vector<int> known; for(int k=0;k<K;++k) if(val[k][0]) known.push_back(k);
      for(int s=0;s<(1<<known.size());++s){ int u=0; vector<int> left; for(size_t j=0;j<known.size();++j) if(s>>j&1) u|=tr[known[j]]; for(int y=0;y<q;++y){ bool in=false; for(size_t j=0;j<known.size();++j) if((s>>j&1)&&val[known[j]][y]==1) in=true; if(!in) left.push_back(Y[y]); } if(H.alpha(left)>rest(u)+t) return; }
      ++cand; CaDiCaL::Solver sat; sat.set("quiet",1); auto f=[&](int k,int y){return 1+k*q+y;};
      for(int k=0;k<K;++k)for(int y=0;y<q;++y) if(val[k][y]) sat.clause(val[k][y]*f(k,y));
      for(int k=0;k<K;++k)for(int y=0;y<q;++y)for(int w=0;w<y;++w) if(H.a[Y[y]][Y[w]]) sat.clause(-f(k,y),-f(k,w));
      for(int k=0;k<K;++k)for(int l=0;l<k;++l) if(!(tr[k]&tr[l])) for(int y=0;y<q;++y) sat.clause(-f(k,y),-f(l,y));
      auto clause=[&](const vector<int>&L,int F){ vector<int> c; for(int k=0;k<K;++k) if(F>>k&1) for(int y:L) c.push_back(f(k,y)); sat.clause(c); };
      vector<vector<int>> big; vector<int> L; std::function<void(int)> ind=[&](int from){ if((int)L.size()>t) big.push_back(L); for(int y=from;y<q;++y){ bool ok=true; for(int u:L) if(H.a[Y[u]][Y[y]]) ok=false; if(ok){ L.push_back(y); ind(y+1); L.pop_back(); } } }; ind(0);
      for(;;){ int r=sat.solve(); if(r==20){ ++no; return; } vector<int> miss(q,0); /* miss[y]: traces y is NOT attached to */ for(int y=0;y<q;++y) for(int k=0;k<K;++k) if(sat.val(f(k,y))<0) miss[y]|=1<<k; int added=0;
        for(const auto&M:big){ int F=(1<<K)-1; for(int y:M) F&=miss[y]; int d=std::min<int>(M.size()-t,4), here=0; for(int B:low[d]) if((F&B)==B){ clause(M,B); ++added; if(++here==3) break; } if(added>=300) break; }
        if(!added){ if(!yes++) std::cout<<"rule found in graph "<<idx<<std::endl; return; } } };
    place(); }
  std::cout<<"B: t="<<t<<" graphs "<<graphs<<" candidates "<<cand<<" rules "<<yes<<" refuted "<<no<<std::endl; return yes?10:20; }
