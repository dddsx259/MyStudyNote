#include <iostream>
#include <string>

using namespace std;

int DFS(int (&tree)[32], int root){
    if(root >= 32 || tree[root] == 0)return 0;
    DFS(tree, root*2+1);
    DFS(tree, root*2+2);
    int left = (root*2+1 < 32) ? tree[root*2+1] : 0;
    int right = (root*2+2 < 32) ? tree[root*2+2] : 0;
    //cout<<"At tree["<<root<<"]:"<<tree[root]<<": left="<<left<<", right="<<right<<endl;
    if(left > right + 1){
        int ll = (root*4+3 < 32) ? tree[root*4+3] : 0;
        int lr = (root*4+4 < 32) ? tree[root*4+4] : 0;
        if(ll > lr){
            cout<<"LL"<<tree[root]<<endl;
            tree[root] = ll + 1;
            return ll + 1;
        }
        else{
            cout<<"LR"<<tree[root]<<endl;
            tree[root] = lr + 1;
            return lr + 1;
        }
    }
    else if(right > left + 1){
        int rl = (root*4+5 < 32) ? tree[root*4+5] : 0;
        int rr = (root*4+6 < 32) ? tree[root*4+6] : 0;
        if(rl > rr){
            cout<<"RL"<<tree[root]<<endl;
            tree[root] = rl + 1;
            return rl + 1;
        }
        else{
            cout<<"RR"<<tree[root]<<endl;
            tree[root] = rr + 1;
            return rr + 1;
        }
    }
    tree[root] = max(left, right) + 1;
    return tree[root];
}

int main(){
    int tree[32] = {0};
    int n=0;
    while(cin>>tree[n++]);
    DFS(tree, 0);
    return 0;
}