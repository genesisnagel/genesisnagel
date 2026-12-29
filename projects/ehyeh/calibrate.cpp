// Feed normalized letter indices, 60 per verse. Sample labeled outgoing queues.
#include <algorithm>
#include <array>
#include <iostream>
#include <random>
#include <string>
using namespace std;
int main(){
 mt19937 rng(314162);
 string ref;
 int seen[10648]={},stamp=0;
 while(cin>>ref){
  int a[60],q[22][60]={},deg[22]={},left[22];
  for(int& x:a)cin>>x;
  for(int i=1;i<60;i++)q[a[i-1]][deg[a[i-1]]++]=a[i];
  auto score=[&](int* x){
   int n=0; ++stamp;
   for(int i=2;i<60;i++){
    int k=x[i-2]*484+x[i-1]*22+x[i];
    if(seen[k]==stamp)n++;
    seen[k]=stamp;
   }
   return n;
  };
  int observed=score(a),used=0,hits=0;
  while(used<9999){
   for(int j=0;j<22;j++){
    left[j]=deg[j];
    shuffle(q[j],q[j]+deg[j],rng);
   }
   int path[60]={a[0]},t=1;
   while(t<60){
    int c=path[t-1];
    if(!left[c])break;
    path[t++]=q[c][--left[c]];
   }
   if(t==60){used++;hits+=score(path)>=observed;}
  }
  cout<<ref<<","<<observed<<","<<hits+1<<"\n";
 }
}
