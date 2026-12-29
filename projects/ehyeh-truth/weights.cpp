// clang++ -O3 -std=c++17 weights.cpp -o weights && ./weights
#include <iostream>
#include <algorithm>
#include <string>
#include <random>
#include <cassert>
#include <vector>
using namespace std;
const u32string alpha=U"אבגדהוזחטיכלמנסעפצקרשת";
const u32string text[]={U"ויאמר",U"אלהימ",U"אל",U"משה",U"אהיה",U"אשר",U"אהיה",U"ויאמר",U"כה",U"תאמר",U"לבני",U"ישראל",U"אהיה",U"שלחני",U"אליכמ"};
int original[]={1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400};
int partitions(int *v,int total){
 if(total%2)return 0;
 // Force first word into the left group. Join two lists of 7-word subsets.
 int L[128]={v[0]},R[128]={},cnt=0;
 static int freq[20000]={};
 for(int i=0;i<7;i++)for(int j=0;j<(1<<i);j++){
   L[j+(1<<i)]=L[j]+v[i+1]; R[j+(1<<i)]=R[j]+v[i+8];
 }
 for(int n:R)freq[n]++;
 for(int n:L)if(n<=total/2)cnt+=freq[total/2-n];
 for(int n:R)freq[n]=0;
 return cnt;
}
int main(){
 vector<int> letters[15];
 for(int j=0;j<15;j++)for(auto c:text[j])letters[j].push_back(alpha.find(c));
 mt19937 rng(314214);
 for(string model:{"full","fixed","tier"}){
   int rev=0,bal=0,both=0,all=0,gr=0,gb=0,gboth=0,gall=0;
   int w[22];copy(original,original+22,w);
   for(int run=0;run<=1000000;run++){
     if(run && model=="full")shuffle(w,w+22,rng);
     if(run && model=="fixed"){
       vector<int> tmp;
       for(int i=0;i<22;i++)if(i!=0&&i!=4&&i!=9)tmp.push_back(w[i]);
       shuffle(tmp.begin(),tmp.end(),rng);
       for(int i=0,k=0;i<22;i++)if(i!=0&&i!=4&&i!=9)w[i]=tmp[k++];
     }
     if(run && model=="tier"){
       shuffle(w,w+9,rng);shuffle(w+9,w+18,rng);shuffle(w+18,w+22,rng);
     }
     int v[15]={},b[15]={},total=0;
     bool match=false;
     for(int j=0;j<15;j++){
       int sign=1;
       for(int i:letters[j]){v[j]+=w[i];b[j]+=sign*w[i];sign=-sign;}
       total+=v[j];
       if(j!=6&&j!=7&&j!=12)for(int k=0;k<j;k++)match|=b[j]==b[k];
     }
     int phrase=2*v[4]+v[5],flip=0;
     if(phrase%10)for(int i=phrase;i;i/=10)flip=10*flip+i%10;
     bool reversal=flip!=phrase && flip==v[3],anyrev=flip!=phrase && find(v,v+15,flip)!=v+15;
     bool ones=b[4]==1 && b[14]==1;
     if(!run){assert(reversal&&ones&&match&&anyrev&&partitions(v,total)==21);continue;}
     rev+=reversal;bal+=ones;both+=reversal&&ones;
     gr+=anyrev;gb+=match;gboth+=anyrev&&match;
     if(anyrev&&match){
       int n=partitions(v,total);
       all+=reversal&&ones&&n==v[4];
       gall+=find(v,v+15,n)!=v+15;
     }
   }
   cout<<model<<" selected "<<rev<<" "<<bal<<" "<<both<<" "<<all
       <<" relaxed "<<gr<<" "<<gb<<" "<<gboth<<" "<<gall<<"\n";
 }
}
