#include<iostream>
#include<vector>
#include<climits>

using namespace std;

    
int v,e, globalS;

class Graph{
public:
    class Edge{
    public:
        int from, to, weight, next;
        Edge(int from, int to, int weight, int next):from(from), to(to), weight(weight), next(next){}
        Edge(){}
    };

    int V;
    vector<int> head;
    vector<Edge> edges;

    Graph(int V):V(V){
        head.resize(V,-1);
    }

    void addEdge(int from, int to, int weight){
        edges.push_back(Edge(from,to,weight,head[from]));
        head[from] = edges.size()-1;
    }

    void cinGraph(){
        for(int i=0;i<e;i++){
            int from,to,weight;
            cin>>from>>to>>weight;
            addEdge(from,to,weight);
            addEdge(to,from,weight);
        }
    }

    void printGraph(){
        for(int i=0;i<V;i++){
            cout<<i<<": ";
            int edgeIdx = head[i];
            while(edgeIdx != -1){
                cout<<"-> (vertex: "<<edges[edgeIdx].to<<", weight: "<<edges[edgeIdx].weight<<") ";
                edgeIdx = edges[edgeIdx].next;
            }
            cout<<endl;
        }
        cout<<"----------------"<<endl;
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

    bool isEmpty(){
        return heap.size()==0;
    }
};

int SPF(Graph &g, vector<int> &stopWeight, int s, int t){
    MinHeap pq(g.V);
    pq.add(s,0);
    for(int i=0;i<g.V;i++){
        if(i==s) continue;
        pq.add(i,INT_MAX);
    }
    while(!pq.isEmpty()){
        int vertex = pq.topV();
        if(vertex == -1)break;
        if(vertex == t) break;
        int topD = pq.topD();
        pq.delMin();
        int edgeIdx = g.head[vertex];
        while(edgeIdx != -1){
            int to = g.edges[edgeIdx].to;
            if(topD + (vertex == globalS || to == t ? 0 : stopWeight[vertex]) + g.edges[edgeIdx].weight < pq.getD(to)){
                /*cout<<"Updating vertex "<<to<<" from "<<pq.getD(to)<<" to "<<topD + (vertex == globalS || to == t ? 0 : stopWeight[vertex]) + g.edges[edgeIdx].weight<<endl;
                cout<<" via vertex "<<vertex<<endl;
                cout<<" Edge weight: "<<g.edges[edgeIdx].weight<<endl;
                cout<<" Stop weight: "<<(vertex == globalS || to == t ? 0 : stopWeight[vertex])<<endl;
                cout<<" Total: "<<topD + (vertex == globalS || to == t ? 0 : stopWeight[vertex]) + g.edges[edgeIdx].weight<<endl;
                cout<<"----------------"<<endl;*/
                pq.decreaseKey(to, topD + (vertex == globalS || to == t ? 0 : stopWeight[vertex]) + g.edges[edgeIdx].weight);
            }
            edgeIdx = g.edges[edgeIdx].next;
        }
    }
    if(pq.topD() == INT_MAX)
        return -1;
    else
        return pq.topD();
}

void F(Graph &g, vector<int> &stopWeight, int s, vector<int>k1, vector<int>k2){
    MinHeap pq(g.V);
    pq.add(s, 0);
    for(int i=0;i<g.V;i++){
        if(i==s) continue;
        pq.add(i,INT_MAX);
    }
        vector<bool> isTarget(g.V,false);
        for(int t : k1)
            isTarget[t] = true;
        int targetLeft = k1.size();
    while(!pq.isEmpty()){
        int vertex = pq.topV();
        if(vertex == -1)break;
        if(isTarget[vertex]){
            targetLeft--;
            if(targetLeft == 0)
                break;
        }
        int topD = pq.topD();
        pq.delMin();
        int edgeIdx = g.head[vertex];
        while(edgeIdx != -1){
            int to = g.edges[edgeIdx].to;
            if(topD + (vertex == s ? 0 : stopWeight[vertex]) + g.edges[edgeIdx].weight < pq.getD(to)){
                pq.decreaseKey(to, topD + (vertex == s ? 0 : stopWeight[vertex]) + g.edges[edgeIdx].weight);
            }
            edgeIdx = g.edges[edgeIdx].next;
        }
    }
    for(int t : k1){
        g.addEdge(v, t, pq.getD(t));
    }
    for(int t : k2){
        g.addEdge(t, v+1, 0);
    }
    
}

int main(){
    int s;
    int n;
    vector<int> k1;
    vector<int> k2;
    vector<int> stopWeight;
    cin>>v>>e;
    stopWeight.resize(v+2);
    Graph g(v+2);
    g.cinGraph();
    
    for(int i=0;i<v;i++)
        cin>>stopWeight[i];

    cin>>n;
    k1.resize(n);
    for(int i=0;i<n;i++){
        cin>>k1[i];
    }
    cin>>n;
    k2.resize(n);
    for(int i=0;i<n;i++){
        cin>>k2[i];
    }

    cin>>s;
    globalS = s;
    //g.printGraph();
    F(g, stopWeight, s, k1, k2);
    //g.printGraph();
    stopWeight[v] = 0;
    stopWeight[v+1] = 0;
    cout<<SPF(g, stopWeight, v, v+1)<<endl;
}