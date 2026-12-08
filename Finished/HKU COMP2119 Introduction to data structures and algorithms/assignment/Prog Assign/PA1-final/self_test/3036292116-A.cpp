#include<iostream>
#include<vector>
#include<climits>

using namespace std;

    
int v,e,s,t;

class Graph{
public:
    class Edge{
    public:
        int from, to, weight, next;
        Edge(int from, int to, int weight, int next):from(from), to(to), weight(weight), next(next){}
        Edge(){}
    };

    int E, V, size;
    vector<int> head;
    vector<Edge> edges;

    Graph(int V, int E):V(V),E(E),size(0){
        head.resize(V,-1);
        edges.resize(E*2);
    }

    void addEdge(int from, int to, int weight){
        size++;
        if(size>E*2){
            edges.push_back(Edge(from,to,weight,head[from]));
            head[from] = size-1;
            return;
        }
        edges[size-1] = Edge(from,to,weight,head[from]);
        head[from] = size-1;
    }

    void cinGraph(){
        for(int i=0;i<e;i++){
            int from,to,weight;
            cin>>from>>to>>weight;
            addEdge(from,to,weight);
            addEdge(to,from,weight);
        }
    }
};

class MinHeap{
public:
    class Node{
    public:
        int vertex, dist;
        Node(int vertex, int dist):vertex(vertex), dist(dist){}
    };

    vector<Node> heap;
    vector<int> pos;//vertex->its idx in heap
    vector<int> dis;//vertex->its dist

    MinHeap(int V){
        pos.resize(V,-1);
        dis.resize(V,INT_MAX);
    }

    void floating(int idx){
        if(idx==0) return;
        int dad = (idx-1)/2;
        if(heap[dad].dist > heap[idx].dist){
            pos[heap[dad].vertex] = idx;
            pos[heap[idx].vertex] = dad;
            swap(heap[dad], heap[idx]);
            floating(dad);
        }
    }

    void sinking(int idx){
        int left = idx*2+1;
        int right = idx*2+2;
        int smallest = idx;
        if(left<heap.size() && heap[left].dist < heap[smallest].dist)
            smallest = left;
        if(right<heap.size() && heap[right].dist < heap[smallest].dist)
            smallest = right;
        if(smallest != idx){
            pos[heap[smallest].vertex] = idx;
            pos[heap[idx].vertex] = smallest;
            swap(heap[smallest], heap[idx]);
            sinking(smallest);
        }
    }

    void add(int vertex, int dist){
        dis[vertex] = dist;
        heap.push_back(Node(vertex, dist));
        pos[vertex] = heap.size()-1;
        floating(heap.size()-1);
    }

    int topV(){
        if(heap.size()==0) return -1;
        return heap[0].vertex;
    }

    int topD(){
        if(heap.size()==0) return -1;
        return heap[0].dist;
    }

    int getIdx(int vertex){
        if(vertex<0 || vertex>=pos.size()) return -1;
        return pos[vertex];
    }

    int getD(int vertex){
        return dis[vertex];
    }

    void delMin(){
        if(heap.size()==0) return;
        pos[heap[0].vertex] = -1;
        heap[0] = heap[heap.size()-1];
        heap.pop_back();
        sinking(0);
    }

    void decreaseKey(int vertex, int newDist){
        heap[pos[vertex]].dist = newDist;
        dis[vertex] = newDist;
        floating(pos[vertex]);
    }
};

int SPF(Graph &g, vector<int> &stopWeight, int s, int t){
    MinHeap pq(g.V);
    pq.add(s,-stopWeight[s]);
    for(int i=0;i<g.V;i++){
        if(i==s) continue;
        pq.add(i,INT_MAX);
    }
    while(true){
        int vertex = pq.topV();
        if(vertex == -1)break;
        if(vertex == t) break;
        int topD = pq.topD();
        pq.delMin();
        int edgeIdx = g.head[vertex];
        while(edgeIdx != -1){
            int to = g.edges[edgeIdx].to;
            if(topD + stopWeight[vertex] + g.edges[edgeIdx].weight < pq.getD(to)){
                pq.decreaseKey(to, topD + stopWeight[vertex] + g.edges[edgeIdx].weight);
            }
            edgeIdx = g.edges[edgeIdx].next;
        }
    }
    if(pq.topD() == INT_MAX)
        return -1;
    else
        return pq.topD();
}

int main(){
    vector<int> stopWeight;
    cin>>v>>e;
    stopWeight.resize(v);
    Graph g(v,e);
    g.cinGraph();
    
    for(int i=0;i<v;i++)
        cin>>stopWeight[i];
    cin>>s>>t;

    if(s==t){
        cout<<0<<endl;
        return 0;
    }

    cout<<SPF(g, stopWeight,s ,t)<<endl;
}