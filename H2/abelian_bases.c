#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <assert.h>
#include <string.h>
enum {maxsize=39};
typedef uint64_t mask;
#define bit(idx) (UINT64_C(1)<<(idx))
int size,base,add[maxsize][maxsize],sub[maxsize][maxsize],word[maxsize],table[maxsize][maxsize],divrow[maxsize][maxsize],selectcol[maxsize];
mask allow[maxsize][maxsize][maxsize],options[maxsize][maxsize];
long long nodes,leaves,bases,good,visits,full;
int check(int order){
    for(int row=0;row<order;row++)for(int mid=0;mid<order;mid++)for(int col=0;col<order;col++)
        if((table[table[row][mid]][col]==table[row][table[mid][col]])!=(row==mid && mid==col))return 0;
    return 1;
}
void visit(int depth,mask todo){
    visits++;
    if(!todo){
        full++;
        for(int row=0;row<size;row++){
            int col=selectcol[row];
            table[row][size]=table[size][col]=table[row][col];table[row][col]=size;
        }
        table[size][size]=size;
        if(check(size+1)){
            puts("witness");for(int idx=0;idx<size;idx++)printf("%d %d\n",word[idx],selectcol[idx]);exit(1);
        }
        for(int row=0;row<size;row++)table[row][selectcol[row]]=table[row][size];
        return;
    }
    int row=-1,best=size+1;
    for(mask rest=todo;rest;rest&=rest-1){
        int idx=__builtin_ctzll(rest),count=__builtin_popcountll(options[depth][idx]);
        if(count<best){row=idx;best=count;}
    }
    todo^=bit(row);
    for(mask choices=options[depth][row];choices;choices&=choices-1){
        int col=__builtin_ctzll(choices);selectcol[row]=col;
        mask rest=todo;
        for(;rest;rest&=rest-1){
            int idx=__builtin_ctzll(rest);
            options[depth+1][idx]=options[depth][idx]&allow[row][col][idx];
            if(!options[depth+1][idx])break;
        }
        if(!rest)visit(depth+1,todo);
    }
}
int passes(int row,int col,int other,int last){
    int val=table[row][col],out=table[other][last];
    if(col==last || val==out)return 0;
    if(col!=other && (table[row][table[col][last]]==out || table[table[row][other]][last]==val))return 0;
    if((val==other && out==col) || (val!=other && out!=col && table[val][last]==table[row][out]))return 0;
    int mid=divrow[row][other];
    if(mid!=col && mid!=other && table[mid][last]==col)return 0;
    return 1;
}
int mult(int first,int second){
    int top=first/base,high=second/base,low=first%base,bottom=second%base;
    return (low*bottom+2*top*high)%base+base*((top*bottom+low*high)%base);
}
int cells[55000][4],num;
void cover(int depth,int idx){
    nodes++;
    for(;idx<num;idx++){
        int slot;
        for(slot=0;slot<4;slot++){
            int pos=cells[idx][slot];
            if(selectcol[pos/size]==pos%size)break;
        }
        if(slot<4)continue;
        for(slot=0;slot<4;slot++){
            int pos=cells[idx][slot],row=pos/size,col=pos%size;
            if(!(options[depth][row]&bit(col)))continue;
            selectcol[row]=col;
            for(int other=0;other<size;other++)options[depth+1][other]=options[depth][other]&allow[row][col][other];
            cover(depth+1,idx+1);
            selectcol[row]=-1;
        }
        return;
    }
    leaves++;
}
void handle(void){
    bases++;num=0;
    for(int row=0;row<size;row++)for(int col=0;col<size;col++){
        int val=add[row][word[sub[col][row]]];
        table[row][col]=val;divrow[row][val]=col;
    }
    for(int row=0;row<size;row++)for(int mid=0;mid<size;mid++)for(int col=0;col<size;col++){
        int first=table[row][mid],second=table[mid][col];
        if((row!=mid || mid!=col) && table[first][col]==table[row][second]){
            cells[num][0]=row*size+mid;cells[num][1]=mid*size+col;
            cells[num][2]=first*size+col;cells[num][3]=row*size+second;num++;
        }
    }

    for(int row=0;row<size;row++){
        selectcol[row]=-1;options[0][row]=(bit(size)-1)^bit(row);
        for(int col=0;col<size;col++)if(col!=row)for(int other=0;other<size;other++)if(other!=row){
            mask choices=0;
            for(int last=0;last<size;last++)if(last!=other && passes(row,col,other,last) && passes(other,last,row,col))choices|=bit(last);
            allow[row][col][other]=choices;
        }
    }
    if(num)cover(0,0);
    else {
        good++;
        if(size==37)options[0][0]=bit(1)|bit(2);
        visit(0,bit(size)-1);
    }
}
void gen(int idx,mask values,mask offsets){
    if(idx==size){handle();return;}
    for(int val=1;val<size;val++)if((values&bit(val)) && (offsets&bit(sub[val][idx]))){
        word[idx]=val;gen(idx+1,values^bit(val),offsets^bit(sub[val][idx]));
    }
}
int main(void){
    int sizes[]={9,9,11,13,25,37},widths[]={3,9,11,13,5,37};
    for(int run=0;run<6;run++){
        size=sizes[run];base=widths[run];
        for(int first=0;first<size;first++)for(int second=0;second<size;second++){
            int val=(first+second)%base+base*((first/base+second/base)%(size/base));
            add[first][second]=val;sub[val][first]=second;
        }
        bases=nodes=leaves=good=visits=full=0;
        if(size<=13)gen(1,bit(size)-2,bit(size)-2);
        else {
            int square[maxsize]={0};
            for(int idx=0;idx<size;idx++)square[mult(idx,idx)]=1;
            for(int left=2;left<size;left++)for(int right=2;right<size;right++){
                mask values=0,offsets=0;
                for(int idx=0;idx<size;idx++){
                    int val=mult(square[idx]?left:right,idx);word[idx]=val;
                    values|=bit(val);offsets|=bit(sub[val][idx]);
                }
                if(values==bit(size)-1 && offsets==values)handle();
            }
        }
        printf("%d %d %lld %lld %lld %lld %lld %lld\n",size,base,bases,good,nodes,leaves,visits,full);fflush(stdout);
    }
}
