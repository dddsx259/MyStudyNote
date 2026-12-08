#include <iostream>
#include <string>
#include <vector>

using namespace std;

struct point{
    int x;
    int y;
    int z;
};

bool compare(point &a, point &b, int axis){
    if(axis%3 == 0) return a.x < b.x;
    if(axis%3 == 1) return a.y < b.y;
    return a.z < b.z;
}

bool compare(point &a, int b, int axis){
    if(axis%3 == 0) return a.x < b;
    if(axis%3 == 1) return a.y < b;
    return a.z < b;
}

bool compare(point &a, int mid, int d, int axis){
    if(axis%3 == 0) return abs(a.x - mid) <= d;
    if(axis%3 == 1) return abs(a.y - mid) <= d;
    return abs(a.z - mid) < d;
}

int selectMid(vector<point> &points, int axis){
    point *start = &points[0];
    point *end = &points[points.size()-1];
    point *mid = &points[points.size()/2];
    if(axis%3 == 0) return (start->x + mid->x + end->x)/3;
    if(axis%3 == 1) return (start->y + mid->y + end->y)/3;
    return (start->z + mid->z + end->z)/3;
}

int bruteForce(vector<point> &points, int minD){
    for(int i=0; i<points.size(); i++){
        for(int j=i+1; j<points.size(); j++){
            int dist = (points[i].x - points[j].x) * (points[i].x - points[j].x) +
                       (points[i].y - points[j].y) * (points[i].y - points[j].y) +
                       (points[i].z - points[j].z) * (points[i].z - points[j].z);
            if(dist < minD){
                minD = dist;
            }
        }
    }
    return minD;
}

int minDist(vector<point> &points, int axis){
    //cout<<"Axis: "<<axis%3<<", Points size: "<<points.size()<<endl;
    if(points.size() <= 1) return INT_MAX;
    if(points.size() <=50) return bruteForce(points, INT_MAX);
    vector<point> left, right;
    int midCoord = selectMid(points, axis);
    //cout<<"Mid coord: "<<midCoord<<endl;
    for(auto &p : points){
        if(compare(p, midCoord, axis)){
            left.push_back(p);
        }
        else{
            right.push_back(p);
        }
    }
    //cout<<"Left size: "<<left.size()<<", Right size: "<<right.size()<<endl;
    int leftD = minDist(left, axis + 1);
    int rightD = minDist(right, axis + 1);
    vector<point> inRange;
    for(auto &p : points){
        if(compare(p, midCoord, min(leftD, rightD), axis)){
            inRange.push_back(p);
        }
    }
    return bruteForce(inRange, min(leftD, rightD));
}

int main(){
    vector<point> points;
    int x,y,z;
    while(cin>>x>>y>>z){
        points.push_back({x,y,z});
    }
    //cout<<points.size()<<endl;
    cout<<minDist(points, 0)<<endl;
    return 0;
}