# Problem 1

## Core Idea:
At any time $t$, the total flow is increased by $n_t$ which donates the number of active jobs at time $t$. Naturally our goal it to minimize the $n_t$, i.e. we want to finish the jobs as soon as possible. 

## Proof of Optimality:
1. Suppose we have:
   + $G$ is the greedy solution that we proposed.
   + $OPT$ is an optimal solution that different from $G$.
   + Time $t$ is the first time that $G$ and $OPT$ choose different jobs.
   + $j_{OPT}$ is the first job that $OPT$ choose different from $G$.
   + $j_G$ is the first job that $G$ choose different from $OPT$.
2. Because of the greedy strategy, at time $t$, $j_G$ must have smaller remaining processing time than $j_{OPT}$. i.e. $r_{j_G} \le r_{j_{OPT}}$.
3. So we consider to adjust the schedule after time $t$: Focus on all time steps that $OPT$ choose either $j_{OPT}$ or $j_G$, we just choose $j_G$ firstly until $j_G$ is finished, consider the effect of this adjustment:
   1. The adjustment only change the finish time of $j_{OPT}$ and $j_G$, so we only focus on $j_{OPT}$ and $j_G$.
   2. After $t$, the contribution of $j_G$ and $j_{OPT}$ to the total flow can be quantified as: $f_{j_G} + f_{j_{OPT}}$.
   3. By our adjustment
      1. The finish time of the firstly finished job between $j_G$ and $j_{OPT}$ won't be later than the original schedule, because $r_{j_G} \le r_{j_{OPT}}$, so processing $j_G$ firstly is the optimal choice.
      2. The finish time of the secondly finished job will be same as the original schedule.
4. So the total flow of the new schedule $S$ is no more than $OPT$, so $S$ is also an optimal solution. And each adjustment won't change the schedule before time $t$ which is same as $G$ and will atleast make the schedule at $t$ same as $G$, which means each adjustment will at least one time step more same as $G$. 
5. So after finite times of adjustment, we can get a schedule that is same as $G$ and also optimal, which means $G$ is also an optimal solution.

Q.E.D.

# Problem 2
## Proof:
1. Firstly we prove a deduction of **Max-flow Min-cut Theorem**: For any minimum cut $(A', B')$, the flow of any crossing edge $(a, b)$ where $a\in A'$ and $b\in B'$ is equal to its capacity, i.e. $f(a, b) = c(a, b)$.
   1. By the theorem, we know that the minimum cut value is equal to the maximum flow value, so we have $\sum_{a\in A', b\in B'}c(a, b) = \sum_{a\in A', b\in B'}f(a, b) - \sum_{a\in A', b\in B'}f(b, a)$.
   2. And by definition of flow, we have $\forall a, b\in V$, $f(a, b) \le c(a, b)$ and $f(b, a) \ge 0$. So to satisfy the above equation, we must have $\forall a\in A', b\in B'$, $f(a, b) = c(a, b)$ and $f(b, a) = 0$.
   3. Then we prove the following lemma:
2. So for any vertex $v$ in such $A$, there is a path from $s$ to $v$ in the final residual graph $G_f$.
3. Suppose $v$ in $B'$, then on the path above, there isn't an edge that satisfies $f(e) = c(e)$, which means there isn;t an edge that can be crossing edge between any minimum cut, which contradicts the supposition that $v$ is in $B'$. So $v$ must be in $A'$ of any minimum cut, which is we want to prove.

<!-->
## Lemma:
+ Consider there are 4 types of vertex:
   1. $S_1$: THe vertices that are reachable from $s$ and can reach $t$ in the original graph $G$.
   2. $S_2$: The vertices that are reachable from $s$ but can't reach $t$ in $G$.
   3. $S_3$: The vertices that can't reachable from $s$ but can reach $t$ in $G$.
   4. $S_4$: The vertices that can't reachable from $s$ and can't reach $t$ in $G$.
+ By those definitions, for any minimum cut $(A', B')$, we have:
  1. $S_2$ must be in $A'$. Otherwise, suppose there is a vertex $v$ in $S_2$ but not in $A'$, then we can move $v$ and all vertices that are reachable from $v$ to $A'$, which will decrease the cut value, which contradicts the definition of minimum cut.
  2. $S_3$ must be in $B'$, by the same reason.
  3. Any vertex $v$ in $S_4$ has no effect on the cut value, because:
     1. If a vertex $v$ in $S_4$ that is in $A'$, all vertices that are reachable from $v$ must be in $A'$. Otherwise, move all vertices that are reachable from $v$ to $A'$ will decrease the cut value, which contradicts the definition of minimum cut.
     2. If a vertex $v$ in $S_4$ that is in $B'$, all vertices that can reach $v$ must be in $B'$, by same reasoning.
     3. So there is no edge between $A'$ and $B'$ that both endpoints are in $S_4$.

## Proof:
1. By the definition of **minimum cut**, $v$ in the $A'$ of minimum cut $(A', B')$ IFF $\sum_{a\in A'}c(a, v) < \sum_{b\in B'}c(v, b)$. So we just need to prove that:
   + $\forall v$ in such $A$, $\sum_{a\in A'}c(a, v) \le \sum_{b\in B'}c(v, b)$.
2. In any process of augmentation, $\forall v\ne t$, the augment path will just pass by $v$ once, which means both exactly one in-edge and one out-edge of $v$ will be changed by same value. 
   1. i.e. both $\sum_{a\in A}c_f(a, v)$ and $\sum_{b\in B}c_f(v, b)$ will be changed by same value. 
3. Since the lemma above and the process of the Ford-Fulkerson algorithm($v$ is reachable from $s$), we can conclude that $v\in S_1$ or $S_2$.
   1. If $v\in S_1$, then we analyze the edges that related to $v$ and cross the cut, by the lemma, there are only two types of edges has effect on the cut value:
      1. $(a, v)$ where $a\in S_1\cup A'$.
      2. $(v, b)$ where $b\in S_1\cup B'$.
      3. Consider any path that from $s$ to $t$ and pass by $v$, because there is no augmentation path after the algorithm in $G_f$ and $v$ is reachable from $s$, there must be an edge on the path after $v$ that is smaller than all edges before that edge on any path from $s$ to $t$. So we can move the head of this edge and all vertices before it to $A'$, which will decrease the cut value, which contradicts the definition of minimum cut. 
   2. If $v\in S_2$, then $v$ must be in $A'$ of any minimum cut, which is we want to prove.
<-->

# Problem 3
## Algorithm:
+ **Input**: 
  + A set of teams $S$.
  + The accumulated wins of each team $w_u$ for $u\in S$.
  + The number of remaining games between each pair of teams $g_{uv}$ for $u, v\in S$.
  + A team $z$.
+ **Output**: Whether team $z$ can have the maximum wins at the end.
### Algorithm steps:
1. We structure the following graph:
   + Vertices:
     + $\frac{(|S|-1)\times (|S|-2)}{2}$ vertices $u_{xy}$, donates the game between team $x$ and team $y$ for any pair of teams $x\ne y\in S$.
     + $S/{z}$ itself, donates the teams except $z$.
     + A virtual sink vertex $t$.
   + Edges: For any pair of teams $x, y\in S$ where $x\ne y$ and $x, y\ne z$, we structure the following edges:
     + $(z, u_{xy})$ with capacity $g_{xy}$.
     + $(u_{xy}, x), (u_{xy}, y)$ with capacity $+\infty$.
     + $(x, t), (y, t)$ with capacity $w_z + \sum_{u\in S}g_{zu} - w_x$ and $w_z + \sum_{u\in S}g_{zu} - w_y$ respectively.
2. We run the max-flow algorithm on the above graph, and check whether the maximum flow is equal to $\sum_{x, y\in S}g_{xy}$.
   + If the maximum flow is equal to $\sum_{x, y\in S}g_{xy}$, then we return "Yes", which means team $z$ can have the maximum wins at the end.
   + Otherwise, we return "No", which means team $z$ can't have the maximum wins at the end.

## Proof of correctness:
We have the followinf constraints of the problem:
1. $\forall x\ne y\in S$, they must play exactly $g_{xy}$ games.
   + In our algorithm, the flow of edge $(z, u_{xy})$ donates the number of games between team $x$ and team $y$.
   + The algorithm only return "Yes" if the total flow is equal to $\sum_{x, y\in S}g_{xy} = \sum_{x\ne y\in S}c(u, u_{xy})$, which means each flow touch the capacity of edge $(z, u_{xy})$, i.e. this constraint is satisfied.
2. $z$ must have the maximum wins at the end.
   + In our algorithm, the flow of edge $(x, t)$ donates the number of wins of team $x$.
   + The capacity of edge $(x, t)$ is $w_z + \sum_{u\in S}g_{zu} - w_x$, which means the flow can never exceed the maximum wins of team $z$ at the end, so this constraint is satisfied.
3. By the definition of max-flow, if there isn't a max-flow which is equal to $\sum_{x, y\in S}g_{xy}$ which is the theoretical max-flow, then the constraints above can't be satisfied at the same time. Otherwise the flow is the solution that satisfies all constraints.

## Time complexity:
+ The number of structuring the graph is $O(|S|^2) + O(|S|) + O(1) + O(|S|^2) = O(|S|^2)$
+ The time complexity of max-flow algorithm can be $O(|V||E|^2)$ by the Edmond-Karp algorithm.
+ So the total time complexity is $O(|S|^6)$.

# Problem 4
We can use the similar algorithm as P3 to solve this problem, just regard $g_{uv} =1$ and $c(u, t) = d$.

## Algorithm:
+ **Input**: 
  + A graph $G=(V, E)$.
  + A number $d$.
+ **Output**: Wether $G$ can be d-orientable.
### Algorithm steps:
1. We structure the following graph:
   + Vertices:
     + $\frac{|V|\times (|V|-1)}{2}$ vertices $u_{xy}$, donate the edge between vertex $x$ and vertex $y$ for any pair of vertices $x\ne y\in V$.
     + $V$ itself.
     + A virtual source vertex $s$.
     + A virtual sink vertex $t$.
   + Edges: For any pair of vertices $x\ne y\in V$, we structure the following edges:
     + $(s, u_{xy})$ with capacity $1$.
     + $(u_{xy}, x), (u_{xy}, y)$ with capacity $1$.
     + $(x, t), (y, t)$ with capacity $d$.
2. We run the max-flow algorithm on the above graph, and check whether the maximum flow is equal to $\sum_{x, y\in V}1$.
   + If the maximum flow is equal to $|E|$, then we return "Yes", which means $G$ can be d-orientable.
   + Otherwise, we return "No", which means $G$ can't be d-orientable.

## Proof of correctness:
Same as P3, we have the following constraints of the problem:
1. Each edge must be oriented in one direction.
   + In our algorithm, the flow of edge $(s, u_{xy})$ donates the orientation of edge between vertex $x$ and vertex $y$.
   + The algorithm only return "Yes" if the total flow is equal to $\sum_{x, y\in V}1 = \sum_{x\ne y\in V}c(s, u_{xy})$, which means each flow touch the capacity of edge $(s, u_{xy})$, i.e. this constraint is satisfied.
2. Each vertex can have at most $d$ outgoing edges.
   + In our algorithm, the flow of edge $(x, t)$ donates the number of incoming edges of vertex $x$.
   + The capacity of edge $(x, t)$ is $d$, which means the flow can never exceed $d$, so this constraint is satisfied.

## Time complexity:
+ The number of structuring the graph is $O(|E|) + O(|V|) + O(1) + O(|E|) = O(|E|)$
+ The time complexity of max-flow algorithm can be $O((|V| + |E|)|E|^2) = O(|E|^3)$ by the Edmond-Karp algorithm.
+ So the total time complexity is $O(|E|^3)$.


# Problem 5
## Algorithm:
+ **Input**:
  + An alphabet of size $n$, each character $c_i$ has a frequency $f_i$ for $i\in \set{1, 2, \ldots, n}$.
+ Output: A tree of prefix code.
### Algorithm steps:
+ **Compressing**:
1. We descending sort the alphabet by the frequency, get the sorted alphabet $(c'_i, f'_i)$.
2. Repeat the following steps until there is only one character:
   1. If there are only two characters:
      1. Suppose they are $A, B$ with frequency $f_A, f_B$ respectively, then we create a new character $C$ with frequency $f_C = f_A + f_B$, and make $A, B$ as the left and right children of $C$, and return the tree with root $C$.
   2. Otherwise, if there are more than two characters, we do the following steps:
      1. Choose the three characters with the smallest frequency, suppose they are $A, B, C$ with frequency $f_A, f_B, f_C$ respectively.
      2. Create a new character $D$ with frequency $f_D = f_A + f_B + f_C$, and make $A, B, C$ as the left, middle and right children of $D$.
      3. Remove $A, B, C$ from the sorted alphabet
      4. Find the position to insert $D$ in the sorted alphabet from the tail to the head.
3. Return the tree with root which is the last remaining character in the sorted alphabet.

+ **Decoding**:
1. For each character in the code, we start from the root of the tree, "0" -> left child, "1" -> middle child, "2" -> right child, until we reach a leaf node.
2. The character of the leaf node is the decoded character.
3. Repeat the above steps until we decode all characters in the code.

### Correctness:
Same as Binary Huffman coding, there isn't any pair of leaf nodes that one's code is the prefix of another's code. If so, then the the first one must has children, which contradicts the definition of leaf node.

### Property:
+ Suppose $n$ is odd, and each time we combine three characters, the number of remaining characters will reduce by two, so the case that there are only two characters will never happen.
+ Here we want to give the upper bound of the mean code length: 
   $$L(T) \le H_3(T) + 1$$
  + Where:
    + $L(T)$ is the mean code length of the tree $T$, define as $L(T) = \sum_{i=1}^n f_i \cdot d_i$ where $d_i$ is the depth of character $c_i$ in the tree $T$.
    + $H_3(T)$ is the ternary entropy of the tree $T$, define as $H_3(T) = - \sum_{i=1}^n f_i \cdot \log_3 f_i$.
  + We use induction to prove the above inequality:
+ Proof:
  1. Base case: When $n=1$(i.e. there is only one character), we have $L(T) = 0$ and $H_3(T) = 0$. $RHS=-(1\cdot \log_3 1) + 1 = 1$, so $L(T) \le H_3(T) + 1$ holds.
  2. Induction step: 
     1. Suppose the inequality holds for many ternart huffman tree, then we want to prove that it also holds for the ternary huffman tree $T'$ that produced by split a leaf of the tree $T$ that satisfies the inequality into three leaves. 
     2. Suppose the leaf we want to split is $D$ and split it into $A, B, C$. We have:
      $$
      \begin{aligned}
      &L(T) &&= \sum_{i}f_i \cdot d_i = \sum_{i\ne D}f_i \cdot d_i + f_D \cdot d_D\\
      &L(T') &&= \sum_{i\ne D}f_i \cdot d_i + f_A \cdot (d_D + 1) + f_B \cdot (d_D + 1) + f_C \cdot (d_D + 1)\\
      & &&= \sum_{i\ne D}f_i \cdot d_i + (f_A + f_B + f_C) \cdot (d_D + 1)\\
      & &&= \sum_{i\ne D}f_i \cdot d_i + f_D \cdot (d_D + 1)\\
      & &&= L(T) + f_D\\
      & &&\le H_3(T) + 1 + f_D\\
      & &&= - \sum_{i\ne D}f_i \cdot \log_3 f_i - f_D \cdot \log_3 f_D + 1 + f_D\\
      \end{aligned}
      $$
     3. And what we want to prove is:
      $$
      \begin{aligned}
      &L(T') &&\le H_3(T') + 1\\
      & &&= - \sum_{i\ne D}f_i \cdot \log_3 f_i - f_A \cdot \log_3 f_A - f_B \cdot \log_3 f_B - f_C \cdot \log_3 f_C + 1\\
      \end{aligned}
      $$
     4. So we just need to prove that:
      $$
      \begin{aligned}
      - \sum_{i\ne D}f_i \cdot \log_3 f_i - f_A \cdot \log_3 f_A - f_B \cdot \log_3 f_B - f_C \cdot \log_3 f_C + 1\ge - \sum_{i\ne D}f_i \cdot \log_3 f_i - f_D \cdot \log_3 f_D + 1 + f_D\\
      \end{aligned}
      $$
     5. We have:
      $$
      \begin{aligned}
      &- \sum_{i\ne D}f_i \cdot \log_3 f_i - f_A \cdot \log_3 f_A - f_B \cdot \log_3 f_B - f_C \cdot \log_3 f_C + 1 + \sum_{i\ne D}f_i \cdot \log_3 f_i + f_D \cdot \log_3 f_D - 1 - f_D\\
      &=f_D\cdot \log_3 f_D - f_A \cdot \log_3 f_A - f_B \cdot \log_3 f_B - f_C \cdot \log_3 f_C + 1 - f_D\\
      &\ge f_D\cdot \log_3 f_D - f_A \cdot \log_3 f_D - f_B \cdot \log_3 f_D - f_C \cdot \log_3 f_D + 1 - f_D\\
      &=1-f_D\\
      &\ge 0
      \end{aligned}
      $$
  3. And we know that all ternary huffman tree can be produced by repeatedly split a leaf of a single tree with only one character, so the inequality holds for all ternary huffman tree.
  4. Q.E.D.