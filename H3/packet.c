#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define END (2*MOD)
static unsigned char tab[END+1][END+1],inv[END+1][END+1],shift[END][MOD];
static int sequence[MOD],root,values[MOD],bits[MOD];
static unsigned long long visits[MOD+1];
static void put(int row,int col,int val,int add){
 for(int idx=0;idx<MOD;idx++){
  int first=shift[row][idx],second=shift[col][idx],out=shift[val][idx];
  tab[first][second]=add?out:END;
  inv[first][out]=add?second:END;
 }
}
static int bad(int row,int col,int val){
 if(row==col)return 0;
 for(int idx=0;idx<END;idx++){
  if(tab[val][idx]!=END && tab[val][idx]==tab[row][tab[col][idx]])return 1;
  if(tab[tab[row][idx]][inv[idx][col]]==val)return 1;
 }
 return 0;
}
static void dfs(int level,int used,int sums,int nonlinear){
 visits[level]++;
 if(level==MOD){puts("leaf");for(int idx=0;idx<MOD;idx++)printf("%d:%d ",values[idx],bits[idx]);puts("");exit(1);}
 int arg=sequence[level];
 unsigned opts=((1u<<MOD)-1)&~used&~((sums|((unsigned long long)sums<<MOD))>>arg);
 if(!level)opts&=2;
 if(level==1)opts&=1;
 while(opts){
  int val=__builtin_ctz(opts);opts&=opts-1;
  int change=nonlinear||((val*root+arg)%MOD!=root);
  if(level==MOD-1&&!change)continue;
  int diff=(arg+val)%MOD,low=2*arg%MOD,high=MOD+2*val%MOD;
  for(int bit=(val==0);bit<=(arg!=0);bit++){
   int out=arg+bit*MOD,top=val+bit*MOD,other=arg+(1-bit)*MOD,mate=val+(1-bit)*MOD;
   put(0,low,out,1);put(MOD,high,top,1);put(0,MOD+diff,other,1);put(MOD,diff,mate,1);
   values[arg]=val;bits[arg]=bit;
   if(!bad(0,low,out)&&!bad(MOD,high,top)&&!bad(0,MOD+diff,other)&&!bad(MOD,diff,mate))
    dfs(level+1,used|(1<<val),sums|(1<<diff),change);
   put(0,low,out,0);put(MOD,high,top,0);put(0,MOD+diff,other,0);put(MOD,diff,mate,0);
  }
 }
}
int main(void){
 memset(tab,END,sizeof tab);memset(inv,END,sizeof inv);
 for(int idx=0;idx<END;idx++)for(int dist=0;dist<MOD;dist++)shift[idx][dist]=idx/MOD*MOD+(idx+dist)%MOD;
 for(root=2;root<MOD;root++){
  int inverse=1;while((root*inverse)%MOD!=1)inverse++;
  if(root>inverse)continue;
  sequence[0]=0;
  for(int idx=1;idx<MOD;idx+=2){sequence[idx]=(idx/2+1)*root%MOD;sequence[idx+1]=MOD-sequence[idx];}
  dfs(0,0,0,0);
  printf("%d:",root);for(int depth=0;depth<=MOD;depth++)printf(" %llu",visits[depth]);puts("");fflush(stdout);
 }
}
