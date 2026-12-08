#include <iostream>
#include <vector>
#include <cmath>
#include <limits>

struct Point3D {
    int x, y, z;
    Point3D(int x_, int y_, int z_) : x(x_), y(y_), z(z_) {}
};

int distance(const Point3D& a, const Point3D& b) {
    return 
        (a.x - b.x) * (a.x - b.x) +
        (a.y - b.y) * (a.y - b.y) +
        (a.z - b.z) * (a.z - b.z)
    ;
}

int shortestDistanceBruteForce(const std::vector<Point3D>& points) {
    int n = points.size();
    int minDist = std::numeric_limits<int>::max();

    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j) {
            int dist = distance(points[i], points[j]);
            if (dist < minDist) {
                minDist = dist;
            }
        }
    }
    return minDist;
}

int main(int argc, char* argv[]) {
    std::vector<int> treeList;
    
    int value;
    while (std::cin >> value) treeList.push_back(value);

    if (treeList.empty() || treeList.size() % 3 != 0) return 1;

    int n = treeList.size() / 3;
    std::vector<Point3D> points;
    points.reserve(n);

    for (int i = 0; i < n; ++i) {
        int x = treeList[3 * i];
        int y = treeList[3 * i + 1];
        int z = treeList[3 * i + 2];
        points.emplace_back(x, y, z);
    }

    int minDist = shortestDistanceBruteForce(points);
    if (n < 2) minDist = 0;
    std::cout << minDist << std::endl;

    return 0;
}