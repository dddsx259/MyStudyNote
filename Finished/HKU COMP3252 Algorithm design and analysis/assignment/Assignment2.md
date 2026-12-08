# P1
## (a)

There are **8** legal pattern, we donate the square with pebbling as 1 and the square without pebbling as 0, then the patterns are:

**0000, 1000, 0100, 0010, 0001, 1010, 0101, 1001**

where the first bit represents the first square.

## (b)

### Algorithm:
1. We initialize a $n\times 8$ table `dp`, where `dp[k][p]` represents the maximum number of the sum of the integers of **the first k columns** and **the pattern of the k column is p**. From P1(a), we know there are only $8$ possible legal patterns, so we can use integers $1-8$ to map each pattern.
2. Obviously we calculate the first column: `dp[1][p]` is the value of the sum of each pattern in column 1
3. For each column $k(k\ge 2)$, we have:
   1. `dp[k][p]` = $\max_\text{p' and p are compatible} \set{dp[k-1][p'] + \text{the value of pattern p in column k}}$
4. The final result is $\max_p\set{dp[n][p]}$

### Time complexity:
For each column, we have at most $8\times 8 = 64$ cases to calculate(suppose each pair of pattern are compatible), which is a constant. So the total time complexity is:
$$
T(n) = n\times 64\times O(1) = O(n)
$$


# P2
We adopt the following notion:
+ $w(T)$: The total weights of the set $T$
+ $w'(T)$: The total weights in approximation of $T$
+ $count(W)$: The total numbers of subsets of $[n]$, that satisfy $\sum_{i\in T}w_i\le W$
  + i.e. |S| = count(W)
+ $count'(W)$: The total numbers of subsets in approximation of $[n]$, that satisfy $\sum_{i\in T}w_i'\le W'$
  + i.e. |S'| = count'(W)

## (1)

We firstly prove that $|S|\le|S'|$

Note that:
$$
\forall T\in [n], \frac{w'(T)}{W'} = \frac{\sum_{i\in T}w_i'}{W'} = \frac{\sum_{i\in T}\lfloor\frac{n^2}{W}w_i\rfloor}{n^2}\le\frac{\sum_{i\in T}\frac{n^2}{W}w_i}{n^2} = \frac{\sum_{i\in T}w_i}{W} = \frac{w(T)}{W}
$$

So for each possible subset $T$ of $S$, it's sum of weights must not bigger that $W'$ in the approximation, i.e. $T$ is also a subset of $S'$.   
i.e. $|S|\le|S'|$

## (2)
Then we prove that $\frac{|S'|}{n+1}\le |S|$.

Consider the upper bound of $w(T)$:
$$
w_i' = \lfloor\frac{n^2}{W}w_i\rfloor\le \frac{n^2}{W}w_i + 1
$$
So we have:
$$
w_i < \frac{W}{n^2}(w_i' - 1)
$$
i.e.
$$
w(T) = \sum_{i\in T} w_i < \sum_{i\in T}\frac{W}{n^2}(w_i' + 1)\le \frac{W}{n^2}(w'(T) + n) = \frac{W}{n^2}w'(T) + \frac{W}{n}
$$
So $\forall w'(T)\le W'$, we have:
$$
w(T) < \frac{W}{n^2}w'(T) + \frac{W}{n} \le \frac{n+1}{n}W
$$
i.e. $\forall T\in S'$, $w(T)$ must not bigger that $\frac{n+1}{n}W$  
Thus $count'(W) = count(\frac{n+1}{n}W)$, so we want to prove:
$$
|S'| = count(\frac{n+1}{n}W) \le (n+1)count(W) = (n+1)|S|
$$

Now we want to prove:
> For each subset $A\in S/S'$(i.e. $w(A)\in(W, (1 + \frac{1}{n})W)$), we can find a corresponding subset A' by just discard one object, so that $|S'| - |S|\le n\cdot|S|$

Which is equivalent to $\forall A\in S/S'$, AI has at least one object which weight is less than $\frac{W}{n}$ so that $w(A) - w \ le W$.

If not, then $w(A) = \sum_{i\in A} w_i < n\cdot \frac{W}{n} = W$, i.e. $A\notin S'$, contraction!

Q.E.D

# P3
## (1)
### Algorithm:
1. We initialize an empty list `dp`, where `dp[i]` donate the longest increasing subsequence which end with $a_i$.
2. `i` from 1 to n, we update the `dp` by:
   1. $dp[i] = \max_{j<i, a_j<a_i} \set{dp[j]} + 1$
3. We return $\max_i\set{dp[i]}$

### Time complexity:

For each integar $a_i$, we need to find a maximum of $(i-1)$ vales, so the total time is:
$$
T(n) = \sum_{i=1}^n (O(i) + O(1)) = O(n^2)
$$

## (2)
### Algorithm:
1. We neutralize an empty list `IS`.
2. `i` from 1 to n, we update the `IS` by:
   1. Use binary search to find the first element in `IS` which is bigger than $a_i$
      1. The we replace this element with $a_i$
   2. If not exist, then we add this element to the end of `IS`
   3. By those updation, we can insure that `IS` is increasing
3. The longest increasing subsequence is `IS`

### Time complexity:
We need at most $n$ search and each search need $O(\log n)$ time, so the total time is:
$$
T(n) = n\times O(\log n) = O(n\log n)
$$


# P4
We adopt the following notions:
+ `dist(i, j)` donate the distiance between vertex i and j
  + i.e. $dist(i, j) = \sqrt{(x_i-x_j)^2 + (y_i-y_j)^2}$
+ The $n$ vertics are numbered clockwisely, from $1$ to $n$.


### Algorithm
1. We first initialize a $n\times n$ empty list `dp[][]`.
   1. Where `dp[i][j]` donate the best triangulation amoung vertices $\set{i, i+1, \dots j}$
2. `len` from $2$ to $n-1$, `start` from `1` to $n-len$
   1. Obviously $end = n - len$
   2. If `len == 2`, i.e. the subproblem is a triangle, `dp[i][j] = 0`
   3. Otherwise, we enumerate the break point `k` from `i+1` to `j-1`
      1. `cost = dp[i][k] + dp[k][j]`
      2. If `k > i+1`(i.e. `i` isn't adjacent to `k`), `cost += dist[i][k]`
      3. If `k < j-1`(i.e. `j` isn't adjacent to `k`), `cost += dist[k][j]`
   4. `dp[i][j]` = $\min_k\set{cost_k}$
3. The result is `dp[1][n]`


### Time complexity
There are $O(n^2)$ subproblems and each subproblem take $O(n)$ time to enimerate the break point, so the total time is:
$$
T(n) = O(n^2) \times O(n) = O(n^3)
$$


# P5
### Algorithm
1. We first initialize a $X\times Y$ empty list `dp[][]`, fill with $0$
2. For each product $(a_i, b_i)$, we assign that
   1. If $a_i\le X$ and $b_i\le Y$, $dp[a_i][b_i] = max(dp[a_i][b_i], v_i)$
   2. If $a_i\le Y$ and $b_i\le X$, $dp[b_i][a_i] = max(dp[b_i][a_i], v_i)$
3. Let `i` from $1$ to $X$, `j` from $1$ to $Y$
   1. We consider cut the cloth horizontally: Let `k` from $1$ to $\lfloor \frac{i}{2}\rfloor$
      1. Obviously `i` can'e be 1($\lfloor \frac{1}{2}\rfloor < 1$)
      2. `dp[i][j] = max(dp[k][j] + dp[i-k][j], dp[i][j])`
   2. We consider cut the cloth vertically: Let `k` from $1$ to $\lfloor \frac{j}{2}\rfloor$
      1. Obviously `j` can'e be 1($\lfloor \frac{1}{2}\rfloor < 1$)
      2. `dp[i][j] = max(dp[i][k] + dp[i][j-k], dp[i][j])`
4. The result is `dp[X][Y]`

### Time complexity
We have $X\times Y$ state of `dp`, and for each cases $(i, j)$, we need to calculate $\lfloor \frac{i}{2}\rfloor + \lfloor \frac{j}{2}\rfloor = O(i + j)$ times `max`. And at first we assign $2n$ values to `dp`. So the total time is:
$$
\begin{aligned}
&T(X, Y, n) = \sum_{i=1}^{X}\sum_{j=1}^{Y} O(i + j) + O(n)\\
&= \sum_{i=1}^{X}\sum_{j=1}^{Y}O(i) + \sum_{i=1}^{X}\sum_{j=1}^{Y} O(j) +O(n)\\
&= Y\cdot\sum_{i=1}^{X}O(i) + X\cdot\sum_{j=1}^{Y} O(j) +O(n)\\
&= O(n + XY(X+Y))
\end{aligned}
$$