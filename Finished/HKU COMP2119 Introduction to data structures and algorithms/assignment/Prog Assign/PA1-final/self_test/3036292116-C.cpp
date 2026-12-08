#include<iostream>
#include<vector>
#include<climits>
#include<queue>

using namespace std;

    
int v,e;

class Graph{
public:
    class Edge{
    public:
        int from, to, weight, next;
        bool visited;
        Edge(int from, int to, int weight, int next):from(from), to(to), weight(weight), next(next), visited(false){}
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

    bool isConnected(int from, int to){
        int edgeIdx = head[from];
        while(edgeIdx != -1){
            if(edges[edgeIdx].to == to)
                return true;
            edgeIdx = edges[edgeIdx].next;
        }
        return false;
    }

    void delEdge(int idx){
        edges[idx].visited = true;
    }

    bool isEdgeVisited(int idx){
        return edges[idx].visited;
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

int BFS(Graph &g, vector<int> &isVisited, int start){
    queue<int> waitlist;
    int minCir = INT_MAX;
    waitlist.push(start);
    isVisited[start] = 0;
    while(!waitlist.empty()){
        int cur = waitlist.front();
        waitlist.pop();
        int edgeIdx = g.head[cur];
        //cout<<"Visiting vertex "<<cur<<", distance from start: "<<isVisited[cur]<<endl;
        while(edgeIdx != -1){
            int to = g.edges[edgeIdx].to;
            if(!g.isEdgeVisited(edgeIdx)){
                //cout<<"  Checking edge: ("<<cur<<" -> "<<to<<") "<<endl;
                //cout<<"Distance from start to "<<to<<": "<<isVisited[to]<<endl;
                waitlist.push(to);
                if(isVisited[to] == -1)
                    isVisited[to] = isVisited[cur] + 1;
                else if(isVisited[to] + isVisited[cur] >=2)
                    minCir = min(minCir, isVisited[to] + isVisited[cur]);
                g.delEdge(edgeIdx);
            }
            edgeIdx = g.edges[edgeIdx].next;
        }
    }
    return minCir == INT_MAX ? -1 : minCir;
}

int main(){
    int s;
    vector<int> visited;
    cin>>v>>e;
    Graph g(v);
    visited.resize(v, -1);
    g.cinGraph();
    for(int _=0;_<v;_++)
        cin>>s;
    cin>>s;
    cout<<BFS(g, visited, s)<<endl;
    return 0;
}