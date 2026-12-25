#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum {size=10,half=5};
int grid[11][11],inv[11][11],rowmask[10],colmask[10],defect[10],extra[10];
long long visits[5];
void change(int row,int col,int val,int add){
 grid[row][col]=add?val:size;inv[row][val]=add?col:size;
 rowmask[row]^=1<<val;colmask[col]^=1<<val;
}
int valid(int row,int col,int val){
 for(int idx=0;idx<size;idx++){
  if(grid[val][idx]<size&&grid[val][idx]==grid[row][grid[col][idx]])return 0;
  if(grid[idx][val]<size&&grid[idx][val]==grid[grid[idx][row]][col])return 0;
  if(grid[idx][grid[inv[idx][row]][col]]==val)return 0;
  if(grid[grid[row][idx]][inv[idx][col]]==val)return 0;
 }
 return 1;
}
void search(int stage,int idx){
 if(!idx)visits[stage]++;
 if(stage==4){puts("leaf");exit(1);}
 if(idx==25){
  if(!stage&&defect[0]!=5)return;
  search(stage+1,0);return;
 }
 int row=(stage/2)*half+idx/half,col=(stage%2)*half+idx%half;
 if(row==col){search(stage,idx+1);return;}
 int mask=1023&~(rowmask[row]|colmask[col]);
 if(stage==0)mask&=31|(defect[0]==5?0:1<<(5+defect[0]));
 if(stage==1&&extra[col])mask&=992;
 if(stage==2&&defect[row])mask&=992;
 if(stage==3)mask&=31;
 while(mask){
  int val=__builtin_ctz(mask);mask&=mask-1;
  int trackrow=(stage==2&&val<5);
  int trackcol=(stage==1&&val<5);
  defect[0]+=stage==0&&val>=5;
  defect[row]+=trackrow;extra[col]+=trackcol;change(row,col,val,1);
  if(valid(row,col,val))search(stage,idx+1);
  change(row,col,val,0);defect[row]-=trackrow;extra[col]-=trackcol;
  defect[0]-=stage==0&&val>=5;
 }
}
int main(void){
 for(int row=0;row<=size;row++)for(int col=0;col<=size;col++)grid[row][col]=inv[row][col]=size;
 for(int idx=0;idx<size;idx++)change(idx,idx,idx,1);
 search(0,0);
 for(int stage=0;stage<5;stage++)printf("%lld ",visits[stage]);puts("");
}
