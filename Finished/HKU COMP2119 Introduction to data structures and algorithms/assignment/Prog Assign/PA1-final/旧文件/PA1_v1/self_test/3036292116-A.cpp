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

    int E, V;
    vector<int> head;
    vector<Edge> edges;

    Graph(int V, int E):V(V),E(E){
        head.resize(V,-1);
        edges.resize(E*2);
    }

    void addEdge(int from, int to, int weight, int idx){
        if(idx >= E*2){
            edges.push_back(Edge(from,to,weight,head[from]));
            head[from] = idx;
            return;
        }
        edges[idx] = Edge(from,to,weight,head[from]);
        head[from] = idx;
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
    vector<int> pos;
    int size;

    MinHeap(int V):size(0){
        pos.resize(V,-1);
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
        if(left<size && heap[left].dist < heap[smallest].dist)
            smallest = left;
        if(right<size && heap[right].dist < heap[smallest].dist)
            smallest = right;
        if(smallest != idx){
            pos[heap[smallest].vertex] = idx;
            pos[heap[idx].vertex] = smallest;
            swap(heap[smallest], heap[idx]);
            sinking(smallest);
        }
    }

    void add(int vertex, int dist){
        heap.push_back(Node(vertex, dist));
        pos[vertex] = size;
        size++;
        floating(size-1);
    }

    int topV(){
        if(size==0) return -1;
        return heap[0].vertex;
    }

    int topD(){
        if(size==0) return -1;
        return heap[0].dist;
    }

    int getIdx(int vertex){
        if(vertex<0 || vertex>=pos.size()) return -1;
        return pos[vertex];
    }

    int getD(int idx){
        if(idx<0 || idx>=size) return -1;
        return heap[idx].dist;
    }

    int getV(int idx){
        if(idx<0 || idx>=pos.size()) return -1;
        return heap[idx].vertex;
    }

    void delMin(){
        if(size==0) return;
        pos[heap[0].vertex] = -1;
        heap[0] = heap[size-1];
        heap.pop_back();
        size--;
        sinking(0);
    }

    void decreaseKey(int idx, int newDist){
        heap[idx].dist = newDist;
        floating(idx);
    }
};

int SPF(Graph &g, vector<int> &stopWeight){
    MinHeap pq(v);
    pq.add(s,0);
    for(int i=0;i<v;i++){
        if(i==s) continue;
        pq.add(i,INT_MAX);
    }
    while(true){
        int vertex = pq.topV();
        if(vertex == -1)break;
        if(vertex == t) break;
        int edgeIdx = g.head[vertex];
        while(edgeIdx != -1){
            int to = g.edges[edgeIdx].to;
            int toIdx = pq.getIdx(to);
            if(toIdx != -1){
                if(pq.topD() + g.edges[edgeIdx].weight + stopWeight[to] < pq.getD(toIdx)){
                    pq.decreaseKey(toIdx, pq.topD() + g.edges[edgeIdx].weight + stopWeight[to]);
                }
            }
            edgeIdx = g.edges[edgeIdx].next;
        }
        pq.delMin();
    }
    if(pq.topD() == INT_MAX)
        return -1;
    else
        return pq.topD()-stopWeight[t];
}

int main(){
    vector<int> stopWeight;
    cin>>v>>e;
    stopWeight.resize(v);
    Graph g(v,e);
    for(int i=0;i<e;i++){
        int from,to,weight;
        cin>>from>>to>>weight;
        g.addEdge(from,to,weight,i*2);
        g.addEdge(to,from,weight,i*2+1);
    }
    for(int i=0;i<v;i++)
        cin>>stopWeight[i];
    cin>>s>>t;

    if(s==t){
        cout<<0<<endl;
        return 0;
    }

    cout<<SPF(g, stopWeight)<<endl;
}