#include <iostream>
#include <string>

using namespace std;

int maxPath = INT_MIN;

int maxSumPath(int (&tree)[32], int root){
    if(tree[root] == 0)return 0;
    int left = maxSumPath(tree, root*2+1);
    int right = maxSumPath(tree, root*2+2);
    int result = tree[root] + max(0, max(left, right));
    maxPath = max(maxPath, max(0, left) + max(0, right) + tree[root]);
    return result;
}

int main(){
    int tree[32] = {0};
    int n=0;
    while(cin>>tree[n++]);
    maxSumPath(tree, 0);
    if(maxPath == INT_MIN)maxPath = 0;
    cout<<maxPath<<endl;
}