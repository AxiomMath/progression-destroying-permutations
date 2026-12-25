#include <stdio.h>
#include <stdlib.h>
enum {size=10};
int board[11][11],labels[5],calls[4];
int passes(void){
 for(int first=0;first<size;first++)for(int mid=0;mid<size;mid++){
  int one=board[first][mid];if(one==size)continue;
  for(int last=0;last<size;last++){
   int lhs=board[one][last];
   if(lhs<size&&lhs==board[first][board[mid][last]]&&(first!=mid||mid!=last))return 0;
  }
 }
 return 1;
}
int canonical(int pos,int used){
 if(pos<5){
  for(int val=0;val<5;val++)if(!(used>>val&1)){
   labels[pos]=val;if(!canonical(pos+1,used|1<<val))return 0;
  }
  return 1;
 }
 for(int row=0;row<5;row++)for(int col=0;col<5;col++){
  int old=board[row][col],other=board[labels[row]][labels[col]];
  int norm=5;if(other<5){norm=0;while(labels[norm]!=other)norm++;}
  if(old>=5)old=5;
  if(old!=norm)return old<norm;
 }
 return 1;
}
void fill(int block,int idx,int holes){
 if(idx==25){
  if(block==0){if(holes!=5)return;calls[0]++;if(!canonical(0,0))return;}
  calls[block+1]++;
  if(block==2)exit(1);
  fill(block+1,0,0);return;
 }
 int row=idx/5+(block==2?5:0),col=idx%5+(block==1?5:0);
 if(row==col){fill(block,idx+1,holes);return;}
 unsigned taken=0;
 for(int line=0;line<size;line++)taken|=(1u<<board[row][line])|(1u<<board[line][col]);
 if(block){
  for(int line=0;line<5;line++)if((block==1?board[line][col]:board[row][line])<5)taken|=31;
 }
 for(int val=0;val<size;val++)if(!(taken>>val&1)){
  if(block==0&&val>=5&&val!=5+holes)continue;
  board[row][col]=val;
  if((block&&idx%5!=4)||passes())fill(block,idx+1,holes+(val>=5));
  board[row][col]=size;
 }
}
int main(void){
 for(int row=0;row<=size;row++)for(int col=0;col<=size;col++)board[row][col]=row==col?row:size;
 fill(0,0,0);for(int idx=0;idx<4;idx++)printf("%d ",calls[idx]);puts("");
}
