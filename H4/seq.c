#include <stdio.h>
#include <stdlib.h>
int grid[11][11], inv[11][11], rows[10], cols[10];
int perm[6]={0,1,2,3,4,5}, back[6]={0,1,2,3,4,5};
int quota[2][10];
long long count[51], blocks, kept, before;
int pivotcol;
void put(int row,int col,int val,int add){
 grid[row][col]=add?val:10;inv[row][val]=add?col:10;
 rows[row]^=1<<val;cols[col]^=1<<val;
}
int fast(int row,int col,int val){
 for(int idx=0;idx<10;idx++){
  if(grid[val][idx]<10&&grid[val][idx]==grid[row][grid[col][idx]])return 0;
  if(grid[idx][val]<10&&grid[idx][val]==grid[grid[idx][row]][col])return 0;
  if(grid[idx][grid[inv[idx][row]][col]]==val)return 0;
  if(grid[grid[row][idx]][inv[idx][col]]==val)return 0;
 }
 return 1;
}
long long tests,passes;
int valid(int row,int col,int val){
 int ok=fast(row,col,val);
#ifdef AUDIT
 if(col<5 || row>=5 || kept<=10){
  tests++;passes+=ok;
  int direct=1;
  for(int first=0;first<10;first++)for(int mid=0;mid<10;mid++){
   int left=grid[first][mid];if(left==10)continue;
   for(int last=0;last<10;last++){
    int right=grid[mid][last];if(right==10)continue;
    if(first==mid&&mid==last)continue;
    if(grid[left][last]<10&&grid[left][last]==grid[first][right])direct=0;
   }
  }
  if(ok!=direct)abort();
 }
#endif
 return ok;
}
int least(int pos,int used,int flip){
 if(pos<5){
  for(int val=0;val<5;val++)if(!(used>>val&1)){
   perm[pos]=val;back[val]=pos;
   if(!least(pos+1,used|1<<val,flip))return 0;
  }
  return 1;
 }
 for(int row=0;row<5;row++)for(int col=0;col<5;col++){
  int old=grid[row][col],other=flip?grid[perm[col]][perm[row]]:grid[perm[row]][perm[col]];
  if((old==5)!=(other==5))return 1;
 }
 for(int row=0;row<5;row++)for(int col=0;col<5;col++){
  int old=grid[row][col],other=flip?grid[perm[col]][perm[row]]:grid[perm[row]][perm[col]];
  old=old>=6?6:old;other=other>=6?6:back[other];
  if(old!=other)return old<other;
 }
 return 1;
}
void cross(int depth){
 if(depth==25 && !(cols[pivotcol]&32)){
  before++;
  for(int rr=6;rr<10;rr++)if(rr!=pivotcol){
   quota[1][rr]++;put(rr,pivotcol,5,1);
   if(valid(rr,pivotcol,5))cross(25);
   put(rr,pivotcol,5,0);quota[1][rr]--;
  }
  return;
 }
 count[depth]++;
 if(depth==50){puts("three blocks");exit(1);}
 int side=depth/25;
 int *inner=side?cols:rows,*outer=side?rows:cols;
 int best=11,choices=0,line=0,value=0;
 if(depth%25<6){
  for(int idx=0;idx<5;idx++){
   int missing=31&~inner[idx];
   while(missing){
    int val=__builtin_ctz(missing);missing&=missing-1;
    int mask=0;
    for(int out=5;out<10;out++)if(quota[side][out]&&!(outer[out]>>val&1)&&
     (side?grid[out][idx]:grid[idx][out])==10)mask|=1<<out;
    int num=__builtin_popcount(mask);if(!num)return;
    if(num<best){best=num;choices=mask;line=idx;value=val;}
   }
  }
 }else{
  for(int idx=0;idx<5;idx++)for(int out=5;out<10;out++){
   if((side?grid[out][idx]:grid[idx][out])<10)continue;
   int mask=992&~(inner[idx]|outer[out]);
   if(!side&&out==pivotcol)mask&=~32;
   int num=__builtin_popcount(mask);if(!num)return;
   if(num<best){best=num;choices=mask;line=idx;value=out;}
  }
 }
 while(choices){
  int bit=__builtin_ctz(choices);choices&=choices-1;
  int out=depth%25<6?bit:value,val=depth%25<6?value:bit;
  int row=side?out:line,col=side?line:out;
  quota[side][out]-=val<5;put(row,col,val,1);
  if(valid(row,col,val))cross(depth+1);
  put(row,col,val,0);quota[side][out]+=val<5;
 }
}
void begin(int idx,int single){
 if(idx==25){
  if(single!=4)return;
  blocks++;if(!least(0,0,0)||!least(0,0,1))return;kept++;
  for(pivotcol=6;pivotcol<10;pivotcol++){
   quota[0][pivotcol]++;cross(0);quota[0][pivotcol]--;
  }
  return;
 }
 int row=idx/5,col=idx%5;
 if(grid[row][col]!=10){begin(idx+1,single);return;}
 int mask=(31|(single<4?1<<(6+single):0))&~(rows[row]|cols[col]);
 while(mask){int val=__builtin_ctz(mask);mask&=mask-1;
  put(row,col,val,1);if(valid(row,col,val))begin(idx+1,single+(val>=6));put(row,col,val,0);
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 int which=atoi(argv[1]);if(which!=5&&which!=7&&which!=13)return 2;
 for(int row=0;row<=10;row++)for(int col=0;col<=10;col++)grid[row][col]=inv[row][col]=10;
 for(int idx=0;idx<10;idx++)put(idx,idx,idx,1);
 for(int idx=5;idx<10;idx++)quota[0][idx]=quota[1][idx]=1;
 put(0,1,5,1);put(which/5,which%5,5,1);
 begin(0,0);
 printf("%d %lld %lld %lld",which,blocks,kept,before);
 for(int idx=0;idx<=50;idx++)printf(" %lld",count[idx]);
 puts("");
 printf("test %lld %lld\n",tests,passes);
}
