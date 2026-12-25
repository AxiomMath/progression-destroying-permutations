#include <stdio.h>
#include <stdlib.h>

static int prime, size, coeff[5], color[38], coord[2][38];
static int component[19], group[2][38], value[2][38];
static long long total, consistent, nodes, leaves;

static int join(int first, int second) {
    int old=color[first], dest=color[second];
    if (old==dest) return 1;
    if (old==0 || old==prime) {
        if (dest==0 || dest==prime) return 0;
        old=color[second]; dest=color[first];
    }
    for (int idx=0; idx<size; idx++) if (color[idx]==old) color[idx]=dest;
    return 1;
}

static int valid(void) {
    for (int layer=0; layer<2; layer++) for (int mid=0; mid<size; mid++) {
        int left=value[layer][mid];
        if (layer*prime==mid || left<0) continue;
        for (int diff=0; diff<size; diff++) {
            int right=value[mid/prime][diff];
            if (right<0) continue;
            int lhs=value[left/prime][(diff/prime)*prime+(mid+diff-left+size)%prime];
            int rhs=value[layer][(right/prime)*prime+(mid+right)%prime];
            if (lhs>=0 && rhs>=0 && lhs/prime==rhs/prime && (left+lhs)%prime==rhs%prime)
                return 0;
        }
    }
    return 1;
}

static void assign(int depth, int last) {
    int selected=component[depth];
    for (int pick=0; pick<2; pick++) {
        if ((selected==0 && pick) || (selected==prime && !pick)) continue;
        for (int layer=0; layer<2; layer++) for (int arg=0; arg<size; arg++)
            if (group[layer][arg]==selected)
                value[layer][arg]=coord[layer][arg]+prime*(pick^layer^(arg/prime));
        nodes++;
        if (depth+1==last) leaves++;
        if (valid()) {
            if (depth+1==last) abort();
            assign(depth+1,last);
        }
    }
    for (int layer=0; layer<2; layer++) for (int arg=0; arg<size; arg++)
        if (group[layer][arg]==selected) value[layer][arg]=-1;
}

static void test(void) {
    total++;
    for (int idx=0; idx<size; idx++) color[idx]=idx;
    for (int col=0; col<2; col++) {
        int match[19]={0};
        for (int layer=0; layer<2; layer++) for (int idx=0; idx<prime; idx++) {
            int bias=layer==col ? 0 : (layer ? coeff[4] : 1);
            int chosen=(idx*coeff[2*layer+col]+bias)%prime;
            coord[layer][col*prime+idx]=chosen;
            int delta=(chosen-idx+prime)%prime;
            if (!layer) match[delta]=chosen;
            else if (!join(match[delta],prime+chosen)) return;
        }
    }
    consistent++;
    int count=0;
    component[count++]=0; component[count++]=prime;
    for (int idx=1; idx<size; idx++) if (idx!=prime && color[idx]==idx)
        component[count++]=idx;
    for (int layer=0; layer<2; layer++) for (int arg=0; arg<size; arg++) {
        group[layer][arg]=color[layer*prime+coord[layer][arg]];
        value[layer][arg]=-1;
    }
    assign(0,count);
}

static void scan(int pos) {
    if (pos==5) { test(); return; }
    for (coeff[pos]=(pos==4 ? 1 : 2); coeff[pos]<prime; coeff[pos]++) scan(pos+1);
}

int main(void) {
    int primes[]={13,17,19};
    for (int idx=0; idx<3; idx++) {
        prime=primes[idx]; size=2*prime;
        total=consistent=nodes=leaves=0;
        scan(0);
        printf("%d %lld %lld %lld %lld\n",size,total,consistent,nodes,leaves);
    }
}
