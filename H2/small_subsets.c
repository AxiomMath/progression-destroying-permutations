#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
enum {maxsize=10};
int size,table[maxsize][maxsize],inv[maxsize][maxsize],startrow[maxsize];
unsigned rows[maxsize],cols[maxsize];
uint64_t roots,nodes,leaves,history[maxsize],fillable;
void cell(int row,int col,int val,int put){
    table[row][col]=put?val:size+1;
    inv[row][val]=put?col:size+1;
    rows[row]^=1u<<val;cols[col]^=1u<<val;
}
int valid(int row,int col,int val){
    for(int other=0;other<size;other++){
        if(table[val][other]<=size && table[val][other]==table[row][table[col][other]])return 0;
        if(table[other][val]<=size && table[other][val]==table[table[other][row]][col])return 0;
        if(table[other][table[inv[other][row]][col]]==val)return 0;
        if(table[table[row][other]][inv[other][col]]==val)return 0;
    }
    return 1;
}
void visit(void){
    nodes++;
    int first=-1,last=-1,best=size+2;unsigned mask=0;
    for(int row=1;row<size;row++)for(int col=0;col<size;col++)if(table[row][col]>size){
        unsigned avail=rows[row]&cols[col];
        int count=__builtin_popcount(avail);
        if(!count)return;
        if(count<best){first=row;last=col;best=count;mask=avail;}
    }
    if(first<0){
        leaves++;
        int count=0,possible=1;
        for(int row=0;row<size;row++)if(inv[row][size]<size){
            count++;
            if(rows[row]!=cols[inv[row][size]])possible=0;
        }
        history[count]++;fillable+=possible;return;
    }
    for(;mask;mask&=mask-1){
        int val=__builtin_ctz(mask);
        cell(first,last,val,1);
        if(valid(first,last,val))visit();
        cell(first,last,val,0);
    }
}
void partition(int start,int smallest){
    if(start==size){
        for(int row=0;row<=size+1;row++)for(int col=0;col<=size+1;col++)table[row][col]=inv[row][col]=size+1;
        for(int idx=0;idx<size;idx++){
            rows[idx]=cols[idx]=(1u<<(size+1))-1;
            cell(idx,idx,idx,1);
        }
        for(int col=1;col<size;col++)cell(0,col,startrow[col],1);
        roots++;visit();return;
    }
    for(int width=smallest;start+width<=size;width++){
        for(int offset=0;offset<width;offset++)startrow[start+offset]=start+(offset+1)%width;
        partition(start+width,width);
    }
}
int main(void){
    for(size=3;size<=7;size++){
        nodes=roots=leaves=fillable=0;
        for(int idx=0;idx<=size;idx++)history[idx]=0;
        for(int path=0;path<size;path++){
            for(int idx=1;idx<=path;idx++)startrow[idx]=idx==path?size:idx+1;
            partition(path+1,2);
        }
        printf("%d %llu %llu %llu %llu :",size,(unsigned long long)roots,(unsigned long long)nodes,(unsigned long long)leaves,(unsigned long long)fillable);
        for(int idx=0;idx<=size;idx++)printf(" %llu",(unsigned long long)history[idx]);
        puts("");fflush(stdout);
    }
}
