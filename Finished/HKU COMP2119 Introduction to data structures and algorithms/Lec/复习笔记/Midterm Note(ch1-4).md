复习笔记.
仅用于摘录lec中, 需要记忆的要点.

1. Recurrence equation
![alt text](image.png)
   1. Telescoping 错位相消法
通过不断带入递归的结果, 直到遇到base case.
   1. Mathematical Induction -> M.I.
   2. **Recursive programming**: Wse a solution of a **smaller** problem to solve a **larger** problem
1. **Algorithm**:
   1.  language independent
   2.  machine independent
   3.  Definition: A finite sequence of **well-defined operations** that halts in a **finite** amount of time
   4.  我们的目的:
       1.  设计/选择合适的算法
       2.  refine/transform it into a computer program
2. Best, worst, and average
![alt text](image-1.png)
   1. Best不能反映问题的复杂度
   2. Average难以计算
   3. Worst好寻找, 除非问题重要时才计算average cost
1. 每种operation的cost难以估量, **依赖machine**, 所以我们选取一个折中的办法:
   只关注函数 **“总操作数”** 的 **growth rate** .这个函数以输入数据规模作为自变量.
1. **Abstruct Data Type ADT**: Specifies the **information we want to maintain** together with a **collection of operations** that manage the information
1. C中三种常见的 **Aggregation Mechanisms**:Array, Record structure, pointer
   ![alt text](image-2.png)
2. Data Structure:
   1. Set
      1. We assume that each element has a “key” field
      2. ![alt text](image-3.png)
      3. ![alt text](image-4.png)
      4. implements:
         1. Array
         2. Linked List
            1. 默认从head插入
            2. 可采用Sentinel Node(Dummy), 作为虚拟头结点
   2. Stack
      1. ![alt text](image-5.png)
   3. Queue
      1. ![](image-6.png)
         1. 用双端链表 Doubly Linked List实现
         2. Array implements, 维护头尾指针
      2. 尾插头删
   4. Graph ADT
3. Hash
   1. ![alt text](image-7.png)
   2. ![alt text](image-8.png)
      1. Chaining
      2. ?
   3. ![](image-9.png)
   4. Load factor: $a=\frac{n}{m}$
   5. **Simple uniform hashing**: 均匀hash, “map the keys in the universe as uniformly as possible over the m slots”、
      将key均匀的分布在hash table中
   1. 选择m:
      1. n: 总储存元素数, a: 负载因子, 为每条chain的平均长度
      2. m: 比 $\frac{n}{a}$ 大且最近的质数
      3. ![alt text](image-12.png)
   2. Open addressing (a.k.a. closed hashing)
      1. 比chaining省空间(不用指针)
      2. 当删除时, 用特殊值表示删除而非null
      3. Increment function: $h(𝑘, 𝑖) = [ℎ1(𝑘) + 𝑓(𝑖)] \mod{𝑚}$
         1. Linear Probing: f线性
            1. 会造成Primary clustering
            2. ![alt text](image-10.png)
         2. Quadratic Probing: f二次函数
            1. 不能遍历整个表
            2. secondary clustering(elements that have the same hash value lie kongwill probe the same slot sequence)
            3. 表长度必须为素数
            4. ![alt text](image-11.png)
            5. ![alt text](image-13.png)
            6. ![alt text](image-14.png)
         3. Double Hashing: f也是哈希函数
            1. ![alt text](image-15.png)
            2. 对于 $h_2(k)$, 有如下限制:
               1. 永远不要值为0
               2. 必须与m互素
         4. 当表负载因子过大时(a>0.5), 需要扩容并重新哈希