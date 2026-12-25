#include <bits/stdc++.h>
#include <cassert>
using namespace std;
using Row=vector<int>;
void run(int m,Row factors){
 int h=1;for(int f:factors)h*=f;
 int n=m*h;
 mt19937 rng(h);
 vector<Row> plusH(h,Row(h));Row neg(h),half(h);
 for(int x=0;x<h;x++)for(int y=0;y<h;y++){
  int z=0,p=1;
  for(int f:factors){z+=((x/p+y/p)%f)*p;p*=f;}
  plusH[x][y]=z;if(!z)neg[x]=y;if(x==y)half[z]=x;
 }
 Row shifts,used(h),rev(n),lab(n);
 for(int x=1;x<h && int(shifts.size())<m;x++)if(x<neg[x]){
  shifts.push_back(x);shifts.push_back(neg[x]);used[x]=used[neg[x]]=1;
 }
 vector<Row> bad(m,Row(m));
 for(int i=0;i<m;i++)for(int j=0;j<m;j++)bad[i][j]=used[half[plusH[shifts[i]][shifts[j]]]];
 for(int a=0;a<n;a++){
  rev[a]=m*plusH[a/m][shifts[a%m]]+((a%m)^1);
  lab[a]=a%m;swap(lab[a],lab[a-a%m+rng()%(a%m+1)]);
 }
 auto key=[&](int a){return m*lab[a]+lab[rev[a]];};
 vector<Row> table(m*m);
 for(int a=0;a<n;a++)table[key(a)].push_back(a);
 auto cost=[&](int a){int count=0;for(int b:table[key(a)])if(a!=b)count+=bad[a%m][b%m];return count;};
 auto change=[&](int a,int b){
  int delta=0;
  for(int i:{a,b,rev[a],rev[b]}){
   auto &v=table[key(i)];delta-=cost(i);v.erase(find(v.begin(),v.end(),i));
  }
  swap(lab[a],lab[b]);
  for(int i:{a,b,rev[a],rev[b]}){delta+=cost(i);table[key(i)].push_back(i);}
  return delta;
 };
 int pos=0,it=0;
 for(;it<100*n;it++){
  int count=0;
  while(count<n && !cost(pos)){pos=(pos+1)%n;count++;}
  if(count==n)break;
  int a=(rng()%2?pos:rev[pos]);int b=a-a%m+rng()%m;
  if(a==b)continue;
  int delta=change(a,b);
  if(delta>0)change(a,b);
  else if(delta==0)pos=rng()%n;
 }
 cerr<<m<<" ";for(int f:factors)cerr<<f<<",";cerr<<" "<<it<<"/"<<n<<endl;
 vector<Row> check(m*m);
 for(int x=0;x<h;x++){
  Row labels(m),targets(h);
  for(int a=x*m;a<(x+1)*m;a++){
   int y=rev[a]/m;
   assert(y!=x && rev[rev[a]]==a && !labels.at(lab[a])++ && !targets.at(y)++);
   assert(plusH[neg[x]][y]==shifts[a%m]);
   for(int b:check[key(a)]){
    int u=half[plusH[x][b/m]],v=half[plusH[y][rev[b]/m]];
    assert(!used[plusH[neg[u]][v]]);
   }
   check[key(a)].push_back(a);
  }
 }
}
void emit(int m,int h,int prev,Row factors){
 if(h%prev)return;
 if(h<2*(accumulate(factors.begin(),factors.end(),h,multiplies<int>())-m)){
  Row all=factors;all.push_back(h);run(m,all);
 }
 for(int a=max(prev,3);a*a<=h;a+=2)if(a%prev==0 && h%(a*a)==0){Row more=factors;more.push_back(a);emit(m,h/a,a,more);}
}
int main(){
 for(int m=4;m<=1024;m*=2)for(int h=m+3;h<2*m;h+=2){
  bool split=false;
  for(int a=3;a*a<=h;a+=2)if(h%a==0 && bit_floor(unsigned(a))*bit_floor(unsigned(h/a))==unsigned(m))split=true;
  if(!split)emit(m,h,1,{});
 }
}
