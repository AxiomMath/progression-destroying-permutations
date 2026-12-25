#include <assert.h>
#include <stdio.h>
#include <string.h>
enum { period=12096 };
int crt[64][7][27], image[period], seen[period], delta[period];
int main(void){
    int first[]={0,0,1,0,1,1,4,6,6,3,5,3,5,2,2,4};
    int second[]={0,0,1,0,1,1,2}, third[]={0,0,1,1};
    int last[]={22,12,5,1,18,23,13,6,20,19,3,26,16,9,14,7,21,11,4,0,17,10,24,2,25,15,8};
    for(int num=0;num<period;num++) crt[num%64][num%7][num%27]=num;
    for(int num=0;num<period;num++){
        image[num]=crt[(9*num+16*second[num%7])%64]
                      [(num+first[num%16])%7][(last[num%27]+third[num%64/16])%27];
        assert(!seen[image[num]]);
        seen[image[num]]=1;
    }
    for(int mid=0;mid<period;mid++) for(int end=0;end<period;end++) if(end!=mid)
        assert((image[end]+image[(2*mid-end+period)%period]-2*image[mid])%period);
    int maximum=0, cases=0;
    for(int rem=1;rem<period;rem++) if(rem%2 && rem%3 && rem%7){
        cases++;
        int best=period;
        for(int coeff=3;coeff<64;coeff+=4){
            memset(delta,0,sizeof delta);
            for(int num=0;num<rem;num++){
                delta[num]++;
                delta[(image[num]+coeff*rem)%period]--;
            }
            int low=0, high=0, sum=0;
            for(int step=0,idx=0;step<period;step++,idx=(idx+rem)%period){
                sum+=delta[idx];
                if(sum<low) low=sum;
                if(sum>high) high=sum;
            }
            assert(sum==0);
            if(high-low<best) best=high-low;
        }
        if(best>maximum) maximum=best;
    }
    printf("%d %d\n",cases,maximum);
}
