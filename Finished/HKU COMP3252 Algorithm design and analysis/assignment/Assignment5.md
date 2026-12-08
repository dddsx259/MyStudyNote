# Problem 1

### Proof:
We want to show that $\text{Vertex Cover} \le_p \text{This problem}$.
1. Suppose we have an instance of the vertex cover problem.
   1. We have a graph $G = (V, E)$ and an integer $k$.
   2. The instance is a subset of vertices $V' \subseteq V$ such that $|V'| \le k$ and for every edge $(u, v) \in E$, at least one of $u$ or $v$ is in $V'$.
2. We consider that:
   1. Each edge $e$ in $G$ corresponds to a subset $S_e$, where $S_e$ contains two endpoints of $e$.
   2. The subset $H$ with at most $k$ elements corresponds to a vertex cover of $G$.
3. If such a vertex cover $H$ exists, then it contains at least one endpoint of each edge in $G$.
4. So we have $\text{Vertex Cover} \le_p \text{This problem}$.


# Problem 2

### Proof:
We want to show that $\text{3-SAT} \le_p \text{This problem}$.
1. Suppose we have an instance of the 3-SAT problem.
   1. We have a boolean formula in conjunctive normal form (CNF) with three literals per clause.
   2. There are $n$ variables and $m$ clauses.
2. We can construct an instance of the problem as follows:
   1. $A$ is an $(n + m)\times (2n)$ matrix.
      1. The top $n$ rows follows: $A_{i, i} = A_{i, n+i} = 1$ for $i = 1, 2, \ldots, n$.
      2. The bottom $m$ rows correspond to the clauses, for the $i-th$ clause:
         1. For each positive literal $x_j$ in a clause, we set $A_{n+i, n+j} = 1$.
         2. For each negative literal $\neg x_j$ in a clause, we set $A_{n+i, j} = 1$.
         3. Other entries in the $i-th$ clause row are set to 0.
   2. $B$ is an $(n + m)\times 1$ vector where:
      1. The top $n$ entries are 1.
      2. The bottom $m$ entries are 2.
   3. $C$ is a $1\times 2n$ vector where:
      1. $C_{i} = C_{n+i} = 10^6$ for $i = 1, 2, \ldots, n$.
   4. $h = \sum_{i=0}^{n}10^i$
3. If there exists a solution $X$ that satisfies $AX \le B$ and $CX \le h$, then we can construct a satisfying assignment for the 3-SAT formula as follows:
   1. For $i = 1, 2, \ldots, n$, if $X_i = 1$, we set $x_i$ to true; otherwise, we set $x_i$ to false.
4. Then we state why it's true:
   1. The first $n$ rows of $AX \le B$ ensure that $X_i + X_{n+i} \le 1$
      1. s.t. Only at most one of $X_i$ and $X_{n+i}$ can be 1, which corresponds to the fact that a variable cannot be both true and false.
   2. And $CX \le h$ ensures that $(X_i + X_{n+i}) \times 10^i \ge 10^i$ for $i = 1, 2, \ldots, n$.
      1. s.t. At least one of $X_i$ and $X_{n+i}$ must be 1, which corresponds to the fact that a variable must be either true or false.
   3. The bottom $m$ rows of $AX \le B$ ensure that for each clause, at least one of the literals is satisfied.
      1. The only probable way of the vector product to add up to 2 is that there are total 3 literals that is either true and negative or false and positive.
      2. Which means that the clause is satisfied if the sum not greater than 2.
5. Therefore, if such a solution $X$ exists, then the corresponding assignment of variables satisfies the 3-SAT formula. Otherwise, if not exists, then the 3-SAT formula is not satisfiable.
6. So we have $\text{3-SAT} \le_p \text{This problem}$.

+ A example of the reduction is shown below:   
+ Suppose we have a 3-SAT formula $(x_1 \lor \neg x_2 \lor x_3) \land (\neg x_1 \lor x_2 \lor \neg x_3)$, then we can construct the following instance of the problem:
$$
\begin{aligned}
A = \begin{bmatrix}
1 & 0 & 0 & 1 & 0 & 0 \\
0 & 1 & 0 & 0 & 1 & 0 \\
0 & 0 & 1 & 0 & 0 & 1 \\
0 & 1 & 0 & 1 & 0 & 1 \\
1 & 0 & 1 & 0 & 1 & 0
\end{bmatrix}, 
B = \begin{bmatrix}
1 \\
1 \\
1 \\
2 \\
2
\end{bmatrix}, 
C = \begin{bmatrix}
10 & 10^2 & 10^3 & 10 & 10^2 & 10^3
\end{bmatrix},
h = 1111
\end{aligned}
$$

# Problem 3
### Proof:
1. Suppose we have an instance of the vertex cover problem.
   1. We have a graph $G = (V, E)$ and an integer $k$.
   2. The instance is a subset of vertices $V' \subseteq V$ such that $|V'| \le d$ and for every edge $(u, v) \in E$, at least one of $u$ or $v$ is in $V'$.
2. Then we construct a new graph $G' = (V', E')$ where:
   1. $V' = V \cup E \cup \{s\}$, where $s$ is a new virtual source vertex.
   2. For each edge $e=(u, v) \in E$, we add $(u, e)$ and $(v, e)$ to $E'$ with weight 1.
   3. For each vertex $v \in V$, we add $(s, v)$ to $E'$ with weight 1.
   4. We set the target vertex set $X = E\cup \{s\}$ and the integer $W = d + |E|$.
3. Next we prove that if there exists a such Steiner tree $T = (V_T, E_T)\subseteq G'$, then there exists a vertex cover $C \subseteq V$ of $G$ with $|C| \le d$.
   1. For each edge $e=(u, v) $, if it is connected to $s$ in the Steiner tree, it must be connected to precisely one of its endpoints $u$ or $v$.
      1. If not only one, the there will be a cycle in the tree, which is a contradiction.
      2. There isn't any other way for $e$ to be connected to $s$.
      3. All vertex $e\in G'$ must connect to $s$, so the contribution of $E$ to the weight of the tree is $|E|$.
   2. Then the vertex $u\in V$ that is connected to $s$ in the Steiner tree must be a vertex cover of $G$.
      1. If not, there will be an edge $e=(u, v)$ that is not covered by any vertex in the tree, which is a contradiction.
      2. The contribution of $V$ to the weight of the tree is at most $W - |E| = d$.
      3. To get the minimum weight, the Steiner tree has to choose minimum number of vertices in $V$ to connect to $s$, which means if there isn't a Stineer tree with weight at most $W$, there isn't a vertex cover with size at most $d$.
   3. Q.E.D.
4. Hence, we have $\text{Vertex Cover} \le_p \text{Steiner Tree}$.

# Problem 4
### Proof:
We want to show that $\text{Subset Sum} \le_p \text{This problem}$.
1. Suppose we have an instance of the subset sum problem.
   1. We have a set of integers $S = \{s_1, s_2, \ldots, s_n\}$ and an integer $t$.
   2. The instance is to determine if there exists a subset of $S$ that sums to $t$.
2. We can construct an instance of the problem as follows:
   1. We create a graph $G$ with:
      1. $V$: $n + 1$ vertices.
      2. $E$:
         1. For each $i = 1, 2, \ldots, n-1$, we add two edge $(v_i, v_{i+1}) = s_i$ and $(v_i, v_{i+1}) = 0$.
         2. We add edge $(v_n, v_0) = s_n$ and $(v_n, v_0) = 0$.
         3. We add edge $(v_0, v_1) = -t$.
         4. For the only probably cycle in the graph $(v_0, v_1, \ldots, v_n)$, the choice of each pair of edges with same endpoints corresponds to the choice of whether to include $s_i$ in the subset or not.
3. If there exists a cycle in $G$ with total weight 0, then we can construct a subset of $S$ that sums to $t$ as the choice of edges in the cycle.
4. So we have $\text{Subset Sum} \le_p \text{This problem}$.

# Problem 5
### Proof:
We want to show that $\text{3-SAT} \le_p \text{This problem}$.
1. Suppose we have an instance of the 3-SAT problem.
   1. We have a boolean formula in conjunctive normal form (CNF) with three literals per clause.
   2. There are $n$ variables and $m$ clauses.
2. We can construct an instance of the problem as follows:
   1. We create $2n$ elements: $\set{a_i} and \set{b_i}$ for $i = 1, 2, \ldots, n$. Where $a_i$ corresponds to the positive literal $x_i$ and $b_i$ corresponds to the negative literal $\neg x_i$.
      1. Moreover, we define that if $a_i$ is red, then $x_i$ is true; if $b_i$ is red, then $x_i$ is false.
   2. The first $n$ subset $C_i = \set{a_i, b_i}$.
   3. For each clause, we create a subset that contains the corresponding literals.
      1. e.g. for the clause $(x_1 \lor \neg x_2 \lor x_3)$, we create a subset $C_{n+1} = \set{a_1, b_2, a_3}$.
3. If there exists a such scheme, then there exists a satisfying assignment for the 3-SAT formula as follows:
   1. For $i = 1, 2, \ldots, n$, if $a_i$ is red, we set $x_i$ to true; otherwise, we set $x_i$ to false.
4. Otherwise, if not exists, then there isn't a satisfying assignment so that:
   1. $a_i \neq b_i$(i.e. $x_i$ cannot be both true and false).
   2. For each clause, at least one of the literals is not red, which means there is at least one of the positive literal's variable is false or at least one of the negative literal's variable is true, which means the clause is not satisfied.
5. Therefore, $\text{3-SAT} \le_p \text{This problem}$.