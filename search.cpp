// Exhaustive search for small families of sets (Section 3 of PROOF.md). Written by OpenAI Codex, shortened by Claude.
//   search v T        Can sets of size <= 5 with total size <= T cover all pairs of v points?
//   search v T m      The same, with m marked sets. A marked set has at most 4 points, and every point lies in a marked set.
//   search v T 6 2    The same with m = 6, and a second collection of at most six sets that also reaches every point.
//                     (size of a set) + (number of the two collections that contain it) <= 5.
// Each point is stored as the list of the sets that contain it. Section 7 of PROOF.md explains why nothing is missed.
#include <cstdlib>
#include <algorithm>
#include <array>
#include <chrono>
#include <iostream>
#include <numeric>
#include <vector>
#include <cstdint>
using namespace std;
constexpr int MAX=110, N=22;
int v,T,H,deg[N],load_[MAX],mask_[MAX],row[N][MAX],cols;
long long visits[N],profiles;
int capacity(int j){return 5-(j<H);}
int limit(int i){return (1<<i)-1;}
bool extend(int i,int start,int taken,int met,int rel,int loss);
int mode;
bool hit(int need,int left,int first){
    if(!need) return true;
    if(!left) return false;
    int a=__builtin_ctz((unsigned)need);
    for(int q=0;q<deg[a];q++){
        int b=row[a][q];
        if(b>=first && load_[b]<capacity(b) && hit(need&~mask_[b],left-1,first)) return true;
    }
    return false;
}
bool terminal(){return !mode || hit(limit(v),6,0);}
bool nextpoint(int i){
    visits[i]++;
    if(i==v) return terminal();
    // rel=0 while tied with the preceding row. For equal degree,
    // lists of indices must be lexicographically nondecreasing.
    return extend(i,0,0,0,(!i||deg[i-1]<deg[i]),0);
}
bool extend(int i,int start,int taken,int met,int rel,int loss){
    if(taken>0 && taken==deg[i]){
        if(met!=limit(i)) return false;
        int old=cols;
        cols=max(cols,row[i][taken-1]+1);
        for(int p=0;p<taken;p++){
            int b=row[i][p]; mask_[b]|=1<<i; load_[b]++;
        }
        // Every point placed must have space for all future points.
        int left=v-i-1;
        bool ok=true;
        for(int a=0;a<=i && ok;a++){
            int avail=0;
            for(int p=0;p<deg[a];p++){
                int b=row[a][p]; avail+=min(left,capacity(b)-load_[b]);
            }
            if(avail<left) ok=false;
        }
        if(ok && nextpoint(i+1)) return true;
        for(int p=0;p<taken;p++){
            int b=row[i][p]; mask_[b]^=1<<i; load_[b]--;
        }
        cols=old;
        return false;
    }
    if(!rel) start=max(start,row[i-1][taken]);
    // Blocks with identical histories and capacity are exchangeable.
    // Choose an initial segment in each tie. Allow as many fresh blocks
    // as needed, taking them consecutively.
    int end=max(cols,start);
    if(H && !taken) end=H-1;
    for(int j=start;j<=end;j++){
        if(load_[j]>=capacity(j)) continue;
        if(j>start && j!=H && mask_[j-1]==mask_[j]) continue;
        int covered=met|mask_[j];
        int wasted=loss+(j<H)+__builtin_popcount(met&mask_[j]);
        if(wasted>4*deg[i]-(v-1)) continue;
        if(j>=cols && covered!=limit(i)) break;
        if(i-__builtin_popcount(covered)>4*(deg[i]-taken-1)) continue;
        row[i][taken]=j;
        if(extend(i,j+1,taken+1,covered,rel || j>row[i-1][taken],wasted)) return true;
    }
    return false;
}
bool partition_degrees(int i,int lo,int total){
    if(i==v){
        if(total) return false;
        profiles++;
        cols=H;
        return nextpoint(0);
    }
    for(int d=total/(v-i);d>=lo;--d){
        deg[i]=d;
        if(partition_degrees(i+1,d,total-d)) return true;
    }
    return false;
}
int main(int argc,char**argv){
    if(argc<3 || argc>5) return 2;
    v=atoi(argv[1]);T=atoi(argv[2]);H=argc>=4?atoi(argv[3]):0; mode=argc==5?atoi(argv[4]):0; if(mode && (H!=6 || mode!=2)) return 2;
    if(v<=1||v>=N||T<0||H<0||T+H>=MAX) return 2;
    auto t=chrono::steady_clock::now();
    // Pad to exactly T by adding unmarked singletons.
    bool yes=partition_degrees(0,(v+2)/4,T);
    cout<<"v="<<v<<" T="<<T<<" marked="<<H<<" mode="<<mode<<" "<<(yes?"FOUND":"NONE")<<" degree profiles="<<profiles<<" visits:";
    for(int i=0;i<=v;i++) cout<<" "<<visits[i];
    cout<<" time="<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;
    if(yes){
        for(int j=0;j<cols;j++){
            cout<<(j<H?"*":"-");
            for(int p=0;p<v;p++) if(mask_[j]&(1<<p)) cout<<" "<<p;
            cout<<endl;
        }
    }
}
