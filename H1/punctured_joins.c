#include <stdio.h>
#include <stdlib.h>
int width,neighbor[20][6];
unsigned allowed[3][20],domains[21][20];
long long nodes,leaves;
int coord[20],minimum,sign;
int add(int first,int last){
    int half=(width+1)/2;
    return (first+last)%half+half*((first/half+last/half)%2);
}
void search(int depth,unsigned unused){
    nodes++;
    if(depth==width){
        leaves++;
        unsigned sums=0;
        for(int row=1;row<=width;row++)sums|=1u<<((width+coord[row]+sign*coord[neighbor[row][4]])%width);
        if(__builtin_popcount(sums)<minimum)minimum=__builtin_popcount(sums);
        return;
    }
    int best=width+1,vertex=-1;
    unsigned mask=0;
    for(int row=1;row<=width;row++)if(domains[depth][row]){
        unsigned opts=domains[depth][row]&unused;
        int count=__builtin_popcount(opts);
        if(!count)return;
        if(count<best){best=count;vertex=row;mask=opts;}
    }
    if(!depth)mask=1;
    while(mask){
        int val=__builtin_ctz(mask);mask&=mask-1;
        coord[vertex]=val;
        for(int row=1;row<=width;row++)domains[depth+1][row]=domains[depth][row];
        domains[depth+1][vertex]=0;
        int good=1;
        for(int slot=0;slot<4;slot++){
            unsigned *dest=&domains[depth+1][neighbor[vertex][slot]];
            if(*dest){*dest&=allowed[(slot/2)^((slot%2)&&(sign<0))][val];if(!*dest)good=0;}
        }
        if(good)search(depth+1,unused^(1u<<val));
    }
}
void run(int size,const int perm[],int bound){
    width=size-1;
    int table[20][20];
    for(int row=0;row<size;row++)for(int diff=0;diff<size;diff++)
        table[row][add(row,diff)]=add(row,perm[diff]);
    for(int row=0;row<size;row++)for(int col=0;col<size;col++){
        if(table[row][row]!=row)abort();
        for(int other=0;other<size;other++){
            if(other!=col && (table[row][col]==table[row][other] || table[col][row]==table[other][row]))abort();
            if((table[table[row][col]][other]==table[row][table[col][other]])!=(row==col && col==other))abort();
        }
    }
    for(int row=1;row<=width;row++){
        neighbor[row][0]=table[0][row];neighbor[row][1]=table[row][0];
        neighbor[table[0][row]][2]=row;neighbor[table[row][0]][3]=row;
        for(int col=1;col<=width;col++)if(!table[row][col]){
            neighbor[row][4]=col;neighbor[col][5]=row;
        }
        domains[0][row]=(1u<<width)-1;
    }
    nodes=leaves=0;int total=0;minimum=width+1;
    for(unsigned mask=0;mask<(1u<<width);mask+=2)if(__builtin_popcount(mask)==bound){
        total++;
        for(int val=0;val<width;val++){
            for(int type=0;type<2;type++)allowed[type][val]=0;
            for(int elem=0;elem<width;elem++)if(mask&(1u<<elem)){
                allowed[0][val]|=1u<<((val+elem)%width);
                allowed[1][val]|=1u<<((val+width-elem)%width);
            }
        }
        search(0,(1u<<width)-1);
    }
    printf("%d %d %d %d %lld %lld %d\n",size,sign,bound,total,nodes,leaves,minimum);
}
int main(void){
    for(sign=1;sign>=-1;sign-=2){
        run(16,(int[]){0,12,9,4,6,10,2,11,1,14,8,3,15,7,13,5},4);
        for(int bound=5;bound<=6;bound++)run(20,(int[]){0,11,14,5,10,18,15,8,7,2,4,16,19,17,12,3,1,13,9,6},bound);
    }
}
