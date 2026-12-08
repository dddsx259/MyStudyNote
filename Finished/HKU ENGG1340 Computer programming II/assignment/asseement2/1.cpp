#include<iostream>

using namespace std;

bool is_prime(int num){
    if(num<=2)return true;
    for(i=2;i*i<=num;i++)if(num%i==0)return false;
    return true;
}

int main(){
    int n;
    cin>>n;
    for(i=n+1;;i++){
        for(j=2;j*j<i;j++)
            if(i%j==0){
                if(is_prime(j)&&is_prime(int(i/j)))
                cout<<j<<" "<<int(i/j)<<" "<<i<<endl;
            }
    }
}