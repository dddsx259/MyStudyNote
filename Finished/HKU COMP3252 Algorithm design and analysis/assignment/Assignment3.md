# Problem 1: Shortest path
## Algorithm:
+ **Input**: 
  + A weighted directed graph $G = (V, E)$
  + Two distinct vertices $u$ and $v$.
+ **Output**:
  + The shortest path between $u$ and $v$.
1. we initialize two dictionary $dist$, $path$ to store the shortest distance and the shortest path from $u$ to each vertex
   1. Set $dist[u] = 0$ and $dist[w] = +\infty$ for all other vertices $w$.
   2. Set $path[u] = [u]$ and $path[w]$ is empty list for all other vertices $w$.
2. For each edge $(x, y)$ in $E$, we slack the edge by:
   1. $dist[y] = \min(dist[y], dist[x] + weight(x, y))$.
   2. If $dist[y]$ is updated, we update the path by $path[y] = path[x] + [y]$.
3. We then repeat step 2 for $k - 1$ times.
4. The shortest path and distance from $u$ to $v$ is given by $path[v]$ and $dist[v]$.

## Correctness:
Each round we slack all $|E|$ edges, at least one edges of the shortest path from $u$ to $v$ will be slacked. Because the shortest path from $u$ to $v$  is guaranteed to have at most $k$ edges, after $k$ rounds, the shortest path will be found.

## Time complexity:
We totally need $O(k)¥ rounds, and each round we slack $|E|$ edges, so the time complexity is $O(k|E|)$.

# Problem 2: Connectivity
## (i)
### Algorithm:
+ **Input**:
  + A directed graph $G = (V, E)$ with $n$ vertices and $m$ edges.
+ **Output**:
  + The vertices that can reach all other vertices in the graph.
Note that if a vertex can reach all other vertices, the set of them must be the first meta SCC vertex in the topological order of the meta-graph.
1. We first find the SCCs.
   1. Initialize an empty stack $S$, an empty list $SCCs$ to store the SCCs and a dictionary $visited$ to keep track of visited vertices.
   2. Randomly select an unvisited vertex $v$.
   3. Perform a depth-first search (DFS) from $v$, marking all reachable vertices as visited.
   4. When a vertex finishes its DFS, we push it onto the stack $S$.
   5. Repeat steps 2-4 until all vertices are visited.
   6. Reverse the graph $G$ to get $G^R$.
   7. Clean the $visited$ dictionary.
   8. While the stack $S$ is not empty:
      1. Pop a vertex $v$ from the stack.
      2. If $v$ is not visited, perform a DFS from $v$ in the reversed graph $G^R$, marking all reachable vertices as visited and adding them to a new SCC.
      3. Add the new SCC to the list $SCCs$.
2. Reverse the list $SCCs$ to get the topological order of the meta-graph.
3. Do a DFS from the first meta SCC vertex, if all SCCs are reachable, then we return the vertices in this SCC. Otherwise, we return an empty list.

### Correctness: 
The correctness of finding the SCCs and the topological order is shown on class. We just prove why the target vertices are that SCC.     

Obciously all vertices in that SCC can reach all SCCs(We had verified), and thus can reach all vertices in the graph. If there is a vertex in another SCC that can reach all vertices, then there must be an edge from that SCC to the first meta SCC vertex in the topological order, which contradicts the definition of the topological order.

### Time complexity:
+ Finding the SCCs takes $O(n + m)$ time. 
+ Building the meta-graph takes $O(m)$ time.
+ Verify the reachability of the first meta SCC vertex takes $O(n + m)$ time.
So the total time complexity is $O(n + m)$.

## (ii)
### Algorithm:
+ **Input**:
  + A directed graph $G = (V, E)$ with $n$ vertices and $m$ edges.
  + A vertex $s$ that cant reach all other vertices in the graph.
+ **Output**:
  + The minimum number of edges that need to be added to make $s$ reach all other vertices in the graph.
1. $G^m$ is the meta-graph of $G$, from the result of (i), $SCCs$ is the topological order of $G^m$.
2. Do a DFS/BFS from the SCC containing $s$ in $G^m$, and mark all reachable SCCs.
3. Let $U$ be the set of unmarked SCCs. In the induced subgraph $G^m[U]$, compute the in-degree of each SCC.
4. The minimum number of edges to add equals the number of SCCs in $U$ with in-degree $0$ in $G^m[U]$ (add one edge from the reachable part to each such SCC).

<!--2. We do a DFS from the first SCC of $SCCs$, and mark all reachable SCCs as visited.
1. Initialize a list $heads$.
2. Add the first SCC of $SCCs$ to the $heads$ list.
3. Troverse the $SCCs$ list, for each unvisited SCC, do a DFS from this SCC:
   1. Add this SCC to the $heads$ list.
   2. Mark all reachable SCCs as visited.
4. Then we add edges from the SCC that contains $s$ to all SCCs in the $heads$ list if there isn't already an edge, and the number of edges we need to add is the length of $heads$ list.-->

### Coorectness:
Firstly, consider only the SCCs that are unreachable from $s$, i.e. $U$. In the DAG $G^m[U]$, every SCC is reachable from some SCC with in-degree 0 (inside $U$).

Secondly, if we add fewer edges than the number of in-degree-0 SCCs in $G^m[U]$, then at least one such SCC still has no incoming new edge from the reachable part, so it is still unreachable from $s$. Conversely, adding one edge to each in-degree-0 SCC in $G^m[U]$ makes all SCCs in $U$ reachable. Hence this number is both necessary and sufficient.

### Time complexity:
+ Finding the SCCs takes $O(n + m)$ time. 
+ Building the meta-graph takes $O(m)$ time. 
+ The DFS takes $O(n + m)$ time. So the total time complexity is $O(n + m)$. 
+ Finding the SCCs with in-degree 0 takes $O(n)$ time.
+ Verifying the edges we need to add takes $O(m)$ time. 

So the total time complexity is $O(n + m)$.

## (iii)
The number of SCCs with in-degree 0 is $a$ and the number of SCCs with out-degree 0 is $b$. Then if there is only one SCC, then the result is 0, otherwise is $\max(a, b)$. Obviously it can be solved same as P2(ii) by $O(m+n)$ time.

### Correctness:
Each time we add an edge from an SCC with out-degree 0 to an SCC with in-degree 0, we can reduce the number of SCCs with out-degree 0 and the number of SCCs with in-degree 0 by at most 1. By making ciecles to make the sub-meat-graph of SCCs strongly connected, we can finally make the whole meta-graph strongly connected. 

If the meta-graph is strongly connected, there must be no SCC with in-degree 0 or out-degree 0, so we need at least $\max(a,b)$ edges to make the meta-graph strongly connected.


# Problem 3: MST
We suppose that the $i$ is the smallest index such that $w(e_i) > w(d_i)$. So we have the following relationship:
$$
w(d_j) \leq w(e_{i-1}) \leq w(d_{i-1}) < w(d_i) < w(e_i),\forall j < i
$$
We consider two subgraph:
+ $A$: the graph with edges $\{e_1, e_2, ..., e_{i-1}\}$.
+ $B$: the graph with edges $\{d_1, d_2, ..., d_{i}\}$.

Note that there is $n-(i-1)$ connected components in $A$, but $B$ has $n-i$ connected components, so there must be an edge in $B$ that connects two connected components in $A$, donate this edge as $d_j$. Obviously $w(d_j) < w(e_i)$. When Kruskal chooses the $i$-th edge, $d_j$ is a valid candidate lighter than $e_i$, so Kruskal cannot choose $e_i$. This contradicts that $e_i$ is the $i$-th edge in the Kruskal MST $T$. Therefore $w(e_i) \leq w(d_i)$ for all $i$.