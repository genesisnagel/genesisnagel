// Read the integer stream from prepare.py. Each trial searches all verses anew.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <vector>
using namespace std;
using Phrase = array<int,4>;
using Key = pair<Phrase,Phrase>;
struct Edge { int left,right; Phrase x,y; };
struct Run { int start, end, next; };
struct Count { int last=-1, hits=0; };

template<class T> void permute(T &x, mt19937 &rng) {
    for (unsigned i=x.size(); i>1; --i) {
        unsigned j;
        do { j=rng(); } while (j < (0u-i)%i);
        swap(x[i-1],x[j%i]);
    }
}

int main(int argc, char **argv) {
    int nw,nv,ben,bat,el,aaron;
    if (!(cin>>nw>>nv>>ben>>bat>>el>>aaron) || nw<1 || nw>100000 || nv!=23213) return 1;
    vector<string> words(nw);
    vector<vector<int>> text(nv);
    for (auto &s:words) {
        if (!(cin>>s) || s.size()>100) return 1;
        for (char c:s) if (c<'a'||c>'v') return 1;
    }
    for (auto &v:text) {
        int n; if (!(cin>>n) || n<1 || n>100) return 1;
        v.resize(n);
        for (int &id:v) if (!(cin>>id) || id<0 || id>=nw) return 1;
    }
    bool outside=argc==2 && string(argv[1])=="outside";
    if (argc>1 && !outside) return 1;
    if (outside) {
        text.erase(text.begin(),text.begin()+5853);
        nv=text.size();
    }
    const array<int,22> base={1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400};
    vector<int> score(nw);
    size_t longest=0;
    for (auto &w:words) longest=max(longest,w.size());
    vector<int> head(1600*longest+1,-1), used, v;
    vector<Run> runs;
    vector<Edge> edges;
    for (char model:string("OWL")) {
        mt19937 rng((model=='W'?31001:31002)+(outside?2:0));
        int trials=model=='O'?1:1999;
        for (int t=1;t<=trials;++t) {
            auto vals=base;
            if (model=='L') permute(vals,rng);
            if (model=='L'||t==1) for (int i=0;i<nw;++i) {
                score[i]=0;
                for (char c:words[i]) score[i]+=vals[c-'a'];
            }
            map<Key,Count> counts, adjacent, kin, triples;
            map<array<Phrase,3>,Count> triangles;
            int bestTriangle=0;
            int bestAdjacent=0, bestKin=0, bestTriple=0, bestOther=0;
            auto update=[](Count &f,int r,int &hi) {
                if (f.last!=r) {
                    f.last=r;
                    hi=max(hi,++f.hits);
                }
            };
            int best=0, accepted=0;
            for (int r=0;r<nv;++r) {
                v=text[r];
                if (model=='W') permute(v,rng);
                runs.clear(); used.clear(); edges.clear();
                int n=v.size();
                for (int i=0;i<n;++i) {
                    int sum=0;
                    for (int j=i;j<min(n,i+4);++j) {
                        sum+=score[v[j]];
                        for (int p=head[sum];p>=0;p=runs[p].next) {
                            auto [a,b,next]=runs[p];
                            if (b>=i || (a==b && i==j)) continue;
                            bool shared=false;
                            for (int l=a;l<=b;++l)
                                for (int k=i;k<=j;++k) shared |= v[l]==v[k];
                            if (shared) continue;
                            array<int,22> diff{};
                            Phrase x{},y{};
                            for (int l=a;l<=b;++l) {
                                x[l-a]=1+v[l];
                                for (char c:words[v[l]]) ++diff[c-'a'];
                            }
                            for (int k=i;k<=j;++k) {
                                y[k-i]=1+v[k];
                                for (char c:words[v[k]]) --diff[c-'a'];
                            }
                            if (diff==array<int,22>{}) continue;
                            ++accepted;
                            // Exploratory: count triples of runs with three qualifying edges.
                            int q=int(runs.size());
                            for (const auto &e:edges) if (e.left==p) {
                                for (const auto &h:edges) if (h.left==e.right && h.right==q) {
                                    array<Phrase,3> tri={e.y,x,y};
                                    sort(tri.begin(),tri.end());
                                    update(triangles[tri],r,bestTriangle);
                                }
                            }
                            edges.push_back({p,q,x,y});
                            if (x>y) swap(x,y);
                            update(counts[{x,y}],r,best);
                            if (b+1==i) {
                                update(adjacent[{x,y}],r,bestAdjacent);
                                if (a==b && j==i+1)
                                    update(triples[{x,y}],r,bestTriple);
                                // Require the exact spelling of ben or bat.
                                if (a==b && j==i+1 && (v[i]==ben || v[i]==bat))
                                    {
                                    auto &f=kin[{x,y}];
                                    update(f,r,bestKin);
                                    if (!(v[a]==el && v[i]==ben && v[j]==aaron))
                                        bestOther=max(bestOther,f.hits);
                                }
                            }
                        }
                        if (head[sum]<0) used.push_back(sum);
                        runs.push_back({i,j,head[sum]});
                        head[sum]=int(runs.size())-1;
                    }
                }
                for (int s:used) head[s]=-1;
            }
            cout<<model<<','<<t<<','<<best<<','<<accepted<<','<<bestAdjacent<<','<<bestKin<<','<<bestTriple<<','<<bestOther<<','<<bestTriangle<<'\n';
        }
    }
}
