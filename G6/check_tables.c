#include <stdio.h>
#include <assert.h>
#include <stdint.h>
static uint16_t table[1000][1000];
int main(void){
    uint16_t size;
    long long triples=0,hits=0;
    int count=0;
    while(fread(&size,sizeof size,1,stdin)==1){
        int n=size;
        assert(n>0 && n<=1000);
        for(int i=0;i<n;i++){
            assert(fread(table[i],sizeof size,n,stdin)==(size_t)n);
            assert(table[i][i]==i);
        }
        for(int i=0;i<n;i++){
            int row[1000]={0},column[1000]={0};
            for(int j=0;j<n;j++){
                int a=table[i][j],b=table[j][i];
                assert(a<n && b<n && !row[a] && !column[b]);
                row[a]=column[b]=1;
            }
        }
        for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){
            int equal=(table[table[x][y]][z]==table[x][table[y][z]]);
            assert(equal==(x==y && y==z));
            hits+=equal;
            triples++;
        }
        count++;
    }
    assert(feof(stdin) && !ferror(stdin));
    printf("%d %lld %lld\n",count,triples,hits);
}
