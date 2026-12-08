#include <iostream>
#include <cmath>
#include "turtle.h"

using namespace std;

void returnToHome(double & x, double & y){
    x=0;
    y=0;
}

bool readInput(double & distance, double & direction){
    cin>>distance>>direction;
    if(distance<=0)return false;
    direction=fmod(direction+360,360.0);
    return true;
}

void move(double & x, double & y, double distance, double direction){
    x+=distance*sin(d2r(direction));
    y+=distance*cos(d2r(direction));
}

void findHome(double x, double y, double & distance, double & direction){
    distance=sqrt(x*x+y*y);
    direction=r2d(atan2(-x,-y));
    direction=fmod(direction+360,360.0);
}