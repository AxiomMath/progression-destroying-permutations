#include <stdio.h>
#include <stdlib.h>
enum {size=10};
int reverse[size],table[size+1][size+1],inv[size+1][size+1];
unsigned rows[size],cols[size];
long long nodes;
void cell(int first,int last,int val,int put){
    rows[first]^=1u<<val;cols[last]^=1u<<val;
    table[first][last]=put?val:size;inv[first][val]=put?last:size;
}
int valid(int first,int last,int val){
    for(int other=0;other<size;other++){
        if(table[val][other]<size && table[val][other]==table[first][table[last][other]])return 0;
        if(table[other][val]<size && table[other][val]==table[table[other][first]][last])return 0;
        if(table[other][table[inv[other][first]][last]]==val)return 0;
        if(table[table[first][other]][inv[other][last]]==val)return 0;
    }
    return 1;
}
void visit(int fixed){
    nodes++;
    int best=size+1,first=-1,last=-1;unsigned mask=0;
    for(int row=0;row<size;row++)for(int ind=row;ind<size;ind++){
        int col=reverse[ind];if(table[row][col]<size)continue;
        unsigned opts=rows[row]&cols[col];
        if(!opts)return;
        int count=__builtin_popcount(opts);
        if(count<best){best=count;mask=opts;first=row;last=col;}
    }
    if(first<0){puts("leaf");exit(1);}
    for(int row=0;row<size;row++)for(int sym=0;sym<fixed;sym++)if(rows[row]&(1u<<sym)){
        for(int ind=row+1;ind<size;ind++)if((rows[ind]&(1u<<sym)) && table[row][reverse[ind]]==size){
            int col=reverse[ind];
            cell(row,col,sym,1);cell(ind,reverse[row],sym,1);
            if(valid(row,col,sym))visit(fixed);
            cell(ind,reverse[row],sym,0);cell(row,col,sym,0);
        }
        return;
    }
    for(int val=fixed;val<size;val++)if(mask&(1u<<val)){
        cell(first,last,val,1);
        cell(reverse[last],reverse[first],reverse[val],1);
        if(valid(first,last,val))visit(fixed);
        cell(reverse[last],reverse[first],reverse[val],0);
        cell(first,last,val,0);
    }
}
int main(void){
    const char *patterns[]={"000123","010203","01111111","00011111","01010111"};
    for(int which=0;which<5;which++){
        int fixed=which<2?4:2;
        for(int row=0;row<=size;row++)for(int col=0;col<=size;col++)table[row][col]=inv[row][col]=size;
        for(int row=0;row<size;row++){
            reverse[row]=row<fixed?row:row^1;
            rows[row]=cols[row]=(1u<<size)-1;
            cell(row,row,row,1);
        }
        for(int row=fixed;row<size;row++)cell(row,reverse[row],patterns[which][row-fixed]-'0',1);
        nodes=0;visit(fixed);printf("%s %lld\n",patterns[which],nodes);fflush(stdout);
    }
}
