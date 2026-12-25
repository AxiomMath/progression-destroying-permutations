#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int order,period,moving,table[16][16],inverse[16][16],rotate[16][16];
unsigned rows[16],cols[16];
long long nodes;
void change(int row,int col,int value,int put){
    for(int step=0;step<period;step++){
        int first=rotate[step][row],last=rotate[step][col],out=rotate[step][value];
        rows[first]^=1u<<out;cols[last]^=1u<<out;
        table[first][last]=put?out:order;inverse[first][out]=put?last:order;
    }
}
int legal(int row,int col,int value){
    for(int other=0;other<order;other++){
        if(table[value][other]!=order && table[value][other]==table[row][table[col][other]])return 0;
        if(table[other][value]!=order && table[other][value]==table[table[other][row]][col])return 0;
        if(table[other][table[inverse[other][row]][col]]==value)return 0;
        if(table[table[row][other]][inverse[other][col]]==value)return 0;
    }
    return 1;
}
void visit(void){
    nodes++;
    int best=order+1,row=-1,col=-1;unsigned mask=0;
    for(int first=0;first<order;first+=period){
        int stride=first==moving?period:1;
        for(int last=0;last<order;last+=stride)if(table[first][last]==order){
            unsigned opts=rows[first]&cols[last];
            if(!opts)return;
            int count=__builtin_popcount(opts);
            if(count<best){best=count;mask=opts;row=first;col=last;}
        }
    }
    if(row<0){puts("completion");exit(1);}
    for(int value=0;value<order;value++)if(mask&(1u<<value)){
        change(row,col,value,1);
        if(legal(row,col,value))visit();
        change(row,col,value,0);
    }
}
void run(int size,int length){
    order=size;period=length;moving=size/length*length;nodes=0;
    for(int first=0;first<=order;first++){
        rows[first]=cols[first]=(1u<<order)-1;
        for(int last=0;last<=order;last++)table[first][last]=inverse[first][last]=order;
        for(int step=0;step<period;step++)rotate[step][first]=first>=moving?first:first/period*period+(first+step)%period;
    }
    for(int first=0;first<moving;first+=period)change(first,first,first,1);
    if(moving<order){table[moving][moving]=inverse[moving][moving]=moving;rows[moving]^=1u<<moving;cols[moving]^=1u<<moving;}
    if(period>1&&moving==order)change(0,period,1,1);
    visit();printf("%d %d %lld\n",size,length,nodes);fflush(stdout);
}
int main(void){
    for(int size=2;size<=7;size++)run(size,1);
    run(10,5);run(14,7);run(10,3);
}
