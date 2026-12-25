#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum {size=13,total=26};
int grid[total][total],image[size],occupied[size],sum_taken[size];
unsigned long long counts[size+1];
int passes(void){
 for(int first=0;first<total;first+=size)for(int mid=0;mid<total;mid++){
  int one=grid[first][mid];if(one<0)continue;
  for(int last=0;last<total;last++){
   int two=grid[mid][last],lhs=grid[one][last];
   if(two>=0&&lhs>=0&&lhs==grid[first][two]&&(first!=mid||mid!=last))return 0;
  }
 }
 return 1;
}
void walk(int arg){
 counts[arg]++;
 if(arg==size)exit(1);
 for(int val=0;val<size;val++){
  int sum=(arg+val)%size;
  if(occupied[val]||sum_taken[sum]||(arg==0&&val!=1))continue;
  image[arg]=val;
  if(arg==size-1){
   int pos=2;while(pos<size&&(1+pos*(image[1]+size-1))%size==image[pos])pos++;
   if(pos==size)continue;
  }
  occupied[val]=sum_taken[sum]=1;
  for(int bit=0;bit<2;bit++){
   if((arg==0&&bit==1)||(val==0&&bit==0))continue;
   for(int flip=0;flip<=1;flip++){
    for(int row=0;row<total;row++){
     int part=row/size,dist=part?val:arg,coord=(row+dist)%size;
     grid[row][size*part+(coord+dist)%size]=flip?-1:size*bit+coord;
     grid[row][size*(1-part)+(row+sum)%size]=flip?-1:size*(1-bit)+coord;
    }
    if(!flip&&passes())walk(arg+1);
   }
  }
  occupied[val]=sum_taken[sum]=0;
 }
}
int main(void){
 memset(grid,-1,sizeof grid);walk(0);
 for(int depth=0;depth<=size;depth++)printf("%llu ",counts[depth]);puts("");
}
