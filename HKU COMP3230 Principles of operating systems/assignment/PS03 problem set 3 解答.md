# PS03 Problem Set #3 — 完整解答

> 完整解答稿, 交稿前自行核对; 中文=说明, English=Answer.
> 来源: `PS03 problem set 3.pdf` (Due 2026-12-01 19:59; 虚拟分 100 → 课程 6 pts)。
> 版式: 每题 `## n.`, 每小问 `### (x)`; 凡存在多个均正确答案的, 并列 **Answer A / Answer B**, 交稿任选其一 (会注明推荐哪份)。
> 记号: $N=2048$, 页 4 KiB, `int` 4 B, $\mathrm{VPN}$ 虚拟页号, $\mathrm{PTE}$ 页表项。

---

## 1. Paging and TLB (40 points)

### (a)

**说明**: 唯一页数只看「矩阵占多少字节」, 与访问顺序无关。矩阵 $2048 \times 2048$ 个 `int`, 每元素 4 B, 共 $2048^2 \times 4 = 16{,}777{,}216$ B $=16\ \mathrm{MiB}$; 页 4 KiB $=4096$ B, 故 $16\ \mathrm{MiB}/4\ \mathrm{KiB}=4096$ 页。因为 16 MiB 恰是 4 KiB 的整数倍, 且元素在内存中连续存放, 即使数组基址不在页边界上也不会多占一页 —— 只是首尾各跨一页的「半页」问题在这里不发生 (基址对齐时) 或不改变页数 (基址错位时仍是 4096 页 + 至多 1 页, 但题设按连续 16 MiB 计)。

**易错**: 漏乘 4 B 得 1024 页; 用 $N/4096$; 把「矩阵元素数 $4{,}194{,}304$」当成页数。

**Answer**:

> The matrix holds $N^{2} = 2048 \times 2048 = 4{,}194{,}304$ integers of 4 bytes each, so it occupies $4{,}194{,}304 \times 4 = 16{,}777{,}216$ bytes $= 16\ \mathrm{MiB}$. With a page size of 4 KiB $= 4096$ bytes, the number of unique pages is
> $$ \frac{16{,}777{,}216}{4096} = 4096\ \text{pages}. $$
> Equivalently, the matrix spans exactly $2^{12}$ virtual pages. Since the row-major layout is contiguous and 16 MiB is an exact multiple of the page size, all 4096 pages are fully used and no extra page is needed.

### (b)(i)

**说明**: 行方向是「顺着内存走」的。固定 $i$, $j$ 每加 1 地址只加 4 B, 一页 4096 B 能装 1024 个元素, 所以连续约 1024 次访问都落在同一页上 —— 只付 1 次 TLB 装入 (外加 1 次可能的页表遍历), 之后 1023 次全部命中。这就是典型的空间局部性: 访问一个地址后, 邻居地址很快会被用到。

**Answer**:

> For a fixed row $i$, `A[i][j]` and `A[i][j+1]` are only 4 bytes apart, because a row is stored contiguously. Consecutive iterations therefore walk through memory linearly, and one 4 KiB page contains $4096/4 = 1024$ consecutive elements. A single page translation loaded into the TLB is reused for roughly 1024 successive accesses before the next page is needed. That is excellent spatial locality: one TLB miss is amortised over a whole page of accesses, and the accesses also fall inside a small number of DRAM pages.

### (b)(ii)

**说明**: 列方向每步跨一整行。`A[j][i]` 的地址是 $\mathrm{base} + (jN+i)\times 4$, $j$ 加 1 地址就加 $N \times 4 = 8192$ B, 正好是 **2 个页**, 所以相邻两次列访问必定落在不同的页上, 页内其余 1023 个元素一个都用不到。$N=2048$ 时, 一次列扫描要碰 2047 个不同页, 散布在整个 16 MiB 上; 而 TLB 只有 256 项, 列方向的工作集 $N$ 页远超容量, LRU 下每次都要重新翻译。

**易错**: 只说「不连续」而不给出跨步 $8192\ \mathrm{B} = 2$ 页; 或说「每页只用 4 B」——精确说是「每页只用 1 个元素, 利用率 $4/4096 = 1/1024$」。

**Answer**:

> For a fixed column $i$, the address of `A[j][i]` is $\mathrm{base} + (jN + i)\times 4$, so incrementing $j$ moves the address by $N \times 4 = 2048 \times 4 = 8192$ bytes, i.e. exactly **two pages**. Consecutive column accesses therefore always land on different pages, and only one element of each page (4 bytes out of 4096) is ever used, so the page utilisation is $1/1024$. Because $N = 2048$ is large, one sweep of a column touches $2047$ distinct pages spread over the full 16 MiB range, giving a working set of $N = 2048$ pages that is eight times bigger than the 256-entry TLB. Under LRU the translation of the next column page has almost always been evicted by the time it is needed again, so nearly every column access misses. The data are spatially adjacent in memory but the traversal order destroys locality.

### (c)

**说明**: $i=0$ 时内层 $j$ 从 1 走到 2047, 访问 `A[j][0]`。页号 $=\lfloor (j \times 2048 \times 4)/4096 \rfloor = \lfloor j \times 8192/4096 \rfloor = 2j$, 所以这 2047 个访问落在页 $2,4,6,\ldots,4094$, **互不相同**, 恰好 2047 页。TLB 初始为空且每页只碰一次 (页内别的元素这趟不访问), 所以每个访问都是 miss: 2047 次 miss, 列访问 miss 率 100%。

**易错**: $j$ 从 $i+1=1$ 开始, 不是 0, 所以是 2047 不是 2048; 别把这趟的行访问 `A[0][j]` (只涉及页 0、1) 混进来 —— 题目只问 `A[j][i]`。

**Answer**:

> For $i = 0$ the inner loop runs $j = 1,\dots,2047$ and touches `A[j][0]`. The page number of `A[j][0]` is $\lfloor j \times 8192 / 4096 \rfloor = 2j$, so the accesses hit the even pages $2, 4, 6, \dots, 4094$. These are $2047$ pairwise distinct pages (page 0 belongs to the row part `A[0][j]`, not to the column part). Since the TLB starts empty and each of these pages is referenced only once in this pass, every one of the $2047$ column accesses is a TLB miss:
> $$ \text{unique pages} = 2047, \qquad \text{TLB misses} = 2047\quad(\text{100\% miss rate}). $$

### (d)

**说明**: 分四步: ① 总访存; ② 行 miss; ③ 列 miss; ④ 合成命中率。

① 内层迭代数 $=\sum_{i=0}^{N-2}(N-1-i)=N(N-1)/2=2{,}096{,}128$。每次迭代对 $A$ 访存 **4 次**: `temp = A[i][j]` (读)、`A[i][j] = A[j][i]` (读 + 写)、`A[j][i] = temp` (写)。所以总访存 $=4 \times 2{,}096{,}128 = 8{,}384{,}512$。忽略 `temp/i/j` 与取指, 符合题意。

② 行: 第 $i$ 行在内存里正好占两页, 页号 $2i$ (装 $j=0..1023$) 与 $2i+1$ (装 $j=1024..2047$)。第 $i$ 行只访问 $j=i+1..2047$:
- $0 \le i \le 1022$ (1023 行): $j$ 跨到 $\ge 1024$, 两页都碰;
- $1023 \le i \le 1792$ (770 行): $j$ 从 $\ge 1024$ 起, 只碰页 $2i+1$;
- $i \ge 1793$ (255 行, 含没有迭代的 $i=2047$): 该行唯一访问的页 $2i+1$ 在上一行已作为列页装入, 中间走过的页数 $2046-i \le 253 < 256$, 换不掉 → 一次也不 miss。

  行页本身在每次迭代都被再访问一次 (与上次只隔 1 次列访问), 永远是最近使用的两项之一, 所以每页只在首次触碰时 miss。LRU 精确计数: $2 \times 1023 + 770 = 2816$; 若忽略尾部保留, 上界为 $2 \times 1023 + 1024 = 3070$。

③ 列: 同一迭代里 `A[j][i]` 的读与写是**同一页**, 第二次必 hit。跨行复用: 同一列页 (页号 $2j+\lfloor i/1024 \rfloor$) 上一次被用在第 $i-1$ 行, 到这一次之间要走约 $2046-i$ 个不同页, 只要这个数超过 256 (即 $i \lesssim 1790$) 就早被换出 → 每迭代 1 次 miss。但尾部 $i \gtrsim 1793$ 时, 这一行的列页集合只有 $2047-i \le 254$ 页, 连同行页能整批留在 TLB 里, 而上一行刚把它们装进去 → 这些行几乎全 hit (共省下约 $\sum_{k=1}^{254} k \approx 32{,}400$ 次)。列 miss: $2{,}063{,}742$ (LRU 精确) / $2{,}096{,}128$ (上界)。

④ 合成:
- **上界式** (标准做法, 交稿推荐): $M \approx 3070 + 2{,}096{,}128 = 2{,}099{,}198$, 命中率 $=1-\dfrac{2{,}099{,}198}{8{,}384{,}512}=\dfrac{6{,}285{,}314}{8{,}384{,}512}\approx 74.96\%\approx 75\%$。
- **精确 LRU 计数**: $M = 2816 + 2{,}063{,}742 = 2{,}066{,}558$, 命中率 $=1-\dfrac{2{,}066{,}558}{8{,}384{,}512}=\dfrac{6{,}317{,}954}{8{,}384{,}512}\approx 75.35\%$。

两版都落在 75% 附近, 题面写 "approximate", 所以 74.9% / 75.0% / 75.4% 都算对, 关键是中间量 (总访存、行 miss、列 miss) 写清楚。

**易错**: 数成 3 次访存 (漏掉读 `A[j][i]`); 认为列读、列写各 miss 一次; 把 swap 的读与写当成两个不同的页; 把 TLB miss 与页表遍历次数混为一谈; 忘记 TLB 初始为空; 完全忽略尾部那 255 行 (对结论影响 <0.5%, 但会让「精确计数」的答案对不上)。

**Answer A** (上界估计, 推荐交这份):

> **Total memory accesses.** The inner loop executes once for each pair $i<j$, i.e.
> $$ \sum_{i=0}^{N-2}(N-1-i)=\frac{N(N-1)}{2}=\frac{2048\times 2047}{2}=2{,}096{,}128\ \text{iterations}. $$
> Each iteration performs four accesses to $A$: a read of `A[i][j]`, a read of `A[j][i]`, a write of `A[i][j]` and a write of `A[j][i]`. Hence the total number of accesses to $A$ is $4 \times 2{,}096{,}128 = 8{,}384{,}512$.
>
> **TLB misses on row accesses.** Row $i$ occupies exactly the two pages $2i$ and $2i+1$. For $i \le 1022$ the accessed range $j = i+1,\dots,2047$ covers both pages (2 compulsory misses); for $i \ge 1023$ it starts at $j \ge 1024$ and covers only page $2i+1$ (1 compulsory miss). Row pages are re-referenced in every iteration, with only one column access in between, so LRU never evicts them, and each page misses at most once:
> $$ M_{\text{row}} = 2\times1023 + 1024 = 3070\quad(\approx 0.04\%\ \text{of all accesses}). $$
>
> **TLB misses on column accesses.** In one iteration the read and the write of `A[j][i]` refer to the same page, so the second of them always hits. Moving to $j+1$ always jumps to another page (stride of two pages), and about $2046-i$ distinct pages are referenced between two uses of the same column page, which is far more than the 256 TLB entries except for the very last rows, so the translation has been evicted. Thus essentially one column miss per iteration:
> $$ M_{\text{col}} \approx 2{,}096{,}128. $$
>
> **Hit rate.**
> $$ M = M_{\text{row}} + M_{\text{col}} \approx 3070 + 2{,}096{,}128 = 2{,}099{,}198, $$
> $$ \text{hit rate} = 1 - \frac{2{,}099{,}198}{8{,}384{,}512} = \frac{6{,}285{,}314}{8{,}384{,}512} \approx 0.7496 \approx 75\%. $$
> The intuition is simple: of the four accesses per iteration only the second access to each of the two pages can be guaranteed hits, and the column accesses contribute an almost 100% miss rate, so the hit rate sits at about three quarters.

**Answer B** (精确 LRU 计数, 可作为加分说明):

> Taking the LRU replacement into account exactly, the last 255 rows behave differently: for $i \ge 1793$ the whole column working set of that row contains only $2047-i \le 254$ pages, and together with its single row page it still fits inside the 256-entry TLB. Those pages were already brought in by the previous row and are not evicted in between, so both the row accesses and the column accesses of the last 255 rows hit almost always. The counts become
> $$ M_{\text{row}} = 2\times1023 + 770 = 2816, \qquad M_{\text{col}} \approx 2{,}063{,}742\ (\text{about }32{,}400\ \text{fewer than one per iteration}), $$
> $$ M = 2{,}816 + 2{,}063{,}742 = 2{,}066{,}558, \qquad \text{hit rate} = 1 - \frac{2{,}066{,}558}{8{,}384{,}512} \approx 0.7535 \approx 75\%. $$
> The result agrees with the estimate of Answer A to within half a percentage point, which is expected since the problem asks for an approximate hit rate.

### (e)

**说明**: 分块的目的: 让一个 $B\times B$ 块的**全部页面**同时在 TLB 里, 于是块内每次换行列都不必重新翻译。关键是把 $B$ 的两个约束分别写出来:

1. **跟页大小挂钩**: 一行里取 $B$ 个相邻元素 = $4B$ 字节。若 $4B \le 4096$, 这段就落在 1 个页里 (这里 $j_{\text{block}}$ 是 $B$ 的倍数, 段起点是 $4B$ 的倍数, 而 $4096$ 也是 $4B$ 的倍数, 所以段不会跨页), 行侧共 $B$ 页。
2. **跟 TLB 容量挂钩**: 列侧要碰 $B$ 个**不同的行**, 每行取 1 个 4 B 元素, 但每行的元素落在该行的不同页上 → 又是 $B$ 页。合计工作集 $\approx B + B = 2B$ 页, 必须 $\le$ TLB 项数 $256$。
3. 再由「一个块的数据本身不超过一页」$B^2\times4 \le 4096 \Rightarrow B \le 32$。

两条一起: $4B\le4096 \Rightarrow B\le1024$; $2B\le256 \Rightarrow B\le128$; $B^2\cdot4\le4096 \Rightarrow B\le32$。取 $B=32$: 块内 1024 个 `int` 正好一页的容量, 工作集 $2B=64$ 页只占 TLB 的 $1/4$, 留够余量。同时 32 整除 $N=2048$, 也整除每页 1024 个 `int`, 块边界与页边界对齐。

**效果估算 (可写进答案)**: 块数 $\approx \dfrac{(N/B)(N/B+1)}{2}\approx\dfrac{N^2}{2B^2}$, 每块首触碰 $2B$ 页 → miss 上界 $\dfrac{N^2}{B}$。$B=32$ 时上界 $\approx 4{,}194{,}304/32 = 131{,}072$; 但因为相邻块会复用同一批页, 实际约 7 万次, 占全部访存不到 1%, 命中率从 $\approx 75\%$ 升到 $\approx 99\%$。

**易错**: ① 只按页大小取 $B=1024$ (一页装 1024 个 int), 此时工作集 $2B=2048$ 页 ≫ 256, TLB 照旧 thrash, 完全没改善; ② 只按 TLB 取 $B=128$ 而不说明「块内段仍在一页内」; ③ 取 $B$ 不整除 2048; ④ 只写一个数字不写 $2B\le256$ 的推导 (题面明确要 "related to the page size and TLB capacity")。

**Answer A** (推荐交这份, $B = 32$):

> **Constraints.** A $B\times B$ block touches two families of pages. Row side: for each of the $B$ rows in the block, the code reads/writes $B$ consecutive integers, i.e. $4B$ bytes, which stay inside a single 4 KiB page as long as $4B \le 4096$; hence $B$ pages. Column side: the transposed accesses `A[j][i]` touch $B$ different rows, one segment of $B$ integers each, which also means $B$ pages. The working set of a block is therefore about $2B$ pages, and it must fit in the TLB:
> $$ 2B \le 256 \;\Longrightarrow\; B \le 128, \qquad 4B \le 4096 \;\Longrightarrow\; B \le 1024. $$
> In addition, a block should not exceed one page of data so that it is naturally page-aligned:
> $$ B^{2}\times 4 \le 4096 \;\Longrightarrow\; B \le 32. $$
> **Choice.** Take $B = 32$. Then $B^{2} = 1024$ integers $= 4\,\mathrm{KiB}$ (exactly one page of data), the working set is $2B = 64$ pages, only a quarter of the 256-entry TLB, and 32 divides both $N = 2048$ and the 1024 integers per page, so block boundaries coincide with page boundaries.
> **Effect.** There are about $\frac{(N/B)(N/B+1)}{2} \approx \frac{N^2}{2B^2}$ blocks and each of them takes at most $2B$ compulsory misses, so the total number of TLB misses is bounded by
> $$ \frac{N^{2}}{B} = \frac{4{,}194{,}304}{32} = 131{,}072, $$
> and in practice it is around 70,000 because adjacent blocks reuse the same set of pages. Compared with about $2.07\times10^{6}$ misses for the non-blocked version (part (d)) this is under 1% of the $8{,}384{,}512$ accesses, so the TLB hit rate rises from about 75% to about 99%.

**Answer B** (同样正确, $B = 64$):

> Take $B = 64$. Every block then touches $B = 64$ row pages and $B = 64$ column pages, a working set of $2B = 128$ pages, which is half of the 256-entry TLB and therefore still safe, while each row segment is $4B = 256$ bytes and still lies inside one page. Because the number of blocks is proportional to $1/B^{2}$ and each block costs $2B$ compulsory misses, the number of misses falls to roughly $N^{2}/B \approx 4{,}194{,}304/64 \approx 65{,}536$ as an upper bound (about 34,000 in practice), i.e. about half of the $B=32$ figure, giving a TLB hit rate of about 99.6%. 64 divides 2048, so the block loop also covers the matrix exactly.

**Answer C** (理论上限, $B = 128$):

> The largest admissible block size is $B = 128$: then $2B = 256$ pages exactly fills the TLB and $4B = 512$ bytes still fits in a page. It minimises the predicted miss count ($N^{2}/B \approx 32{,}768$, about 31,000 in practice), but leaves no TLB slack for the row pages and the code/data of the process, so in practice $B = 32$ or $B = 64$ is preferred. Any $B$ with $4B \le 4096$, $2B \le 256$ and $B \mid 2048$ (i.e. $32 \le B \le 128$ in powers of two) is a correct answer.

---

## 2. Memory Management (30 points)

### (a)

**说明**: 单级页表要覆盖**整个**虚拟地址空间, 与进程实际用了多少无关。虚拟页数 $=2^{32}/2^{12}=2^{20}=1{,}048{,}576$; 每项 4 B, 故 $2^{20}\times4\ \mathrm{B}=2^{22}\ \mathrm{B}=4\ \mathrm{MiB}$。100 个进程各自一份 $\to 400\ \mathrm{MiB}$。注意 $2^{22}$ B 恰好是 4 MiB (不是 4 MB), 100 份就是 400 MiB。

**Answer**:

> A single-level page table needs one PTE per virtual page, and the address space contains $2^{32}/2^{12} = 2^{20} = 1{,}048{,}576$ virtual pages, so the table has
> $$ 2^{20}\ \text{entries} \times 4\ \mathrm{B} = 2^{22}\ \mathrm{B} = 4\ \mathrm{MiB}\ \text{per process}. $$
> With 100 concurrent processes the page tables alone consume
> $$ 100 \times 4\ \mathrm{MiB} = 400\ \mathrm{MiB} = 409{,}600\ \mathrm{KiB} $$
> of physical RAM, regardless of how much memory each process actually uses — a 4 MiB table is paid even by a process with one valid page.

### (b)(1)

**说明**: 两级都按需分配: 一个进程哪怕只用 1 页, 也必须有一个页目录 (Outer) 才有地方存那一个 PDE, 而该 PDE 指向的 1 个 Inner 页表里只填 1 个有效 PTE。故 Outer 1 帧 + Inner 1 帧 $=2$ 帧 $=8\ \mathrm{KiB}$。对比单级的 4 MiB, 这就是两级页表的意义。

**Answer**:

> A tiny process needs one **Outer page directory** frame (to hold the PDE for its single PDI) plus one **Inner page table** frame (holding the single valid PTE), i.e.
> $$ 1 + 1 = 2\ \text{frames} = 8\ \mathrm{KiB}. $$
> Only one of the 1024 entries of each node is valid; the remaining 1023 entries in the inner table are simply marked invalid, which costs nothing.

### (b)(2)

**说明**: 用满 4 GiB 时, 1024 个 PDI 各需要一个 Inner 节点, 加上 1 个页目录: $1 + 1024 = 1025$ 帧 $=4100\ \mathrm{KiB}=4.00390625\ \mathrm{MiB}$。为什么反而更费? 因为单级页表的 $2^{20}$ 个 PTE 正好 $=1024$ 个 4 KiB 帧, 一级就已经「无冗余」; 两级的 Inner 节点总大小恰好等于单级页表, 页目录那 1 帧 (4 KiB) 是纯额外开销, 占 $1/1024\approx0.098\%$。两级只有在**稀疏**地址空间里才省 (见 (c))。

**Answer**:

> A process that uses all 4 GiB needs one Outer page directory frame and, for each of the $2^{10} = 1024$ PDIs, one Inner page table frame, so the total is
> $$ 1 + 1024 = 1025\ \text{frames} = 1025 \times 4\ \mathrm{KiB} = 4100\ \mathrm{KiB} = 4.00390625\ \mathrm{MiB}. $$
> The single-level table in part (a) needs exactly $2^{20}$ PTEs $= 1024$ frames $= 4096\ \mathrm{KiB} = 4\ \mathrm{MiB}$. In the worst case the two-level scheme therefore consumes **one extra frame ($4\ \mathrm{KiB}$, about $0.098\%$ more)**: the $1024$ inner page tables together hold exactly the same $2^{20}$ PTEs as the linear table, so the outer page directory is pure overhead. Two-level paging saves memory only when the address space is sparse, because then most PDIs are invalid and their inner tables are never allocated.

### (c)(1)

**说明**: 页表开销由「有效页落在哪些 PDI」决定。

- A 的 VPN $0..1023$: $\mathrm{PDI}=\mathrm{VPN}\gg10 = 0$ 全是 0, 全部挤在 1 个 Inner 节点里 → 1 Outer + 1 Inner $=2$ 帧 $=8\ \mathrm{KiB}$。
- B 的 VPN $k\times1024$: $\mathrm{PDI}=k,\ \mathrm{PTI}=0$, 1024 个 VPN 落在 1024 个不同 PDI → 每个 PDI 一个 Inner 节点 → $1+1024=1025$ 帧 $=4100\ \mathrm{KiB}$。
- 同样 4 MB 数据, 页表差 $4100/8 = 512.5$ 倍。

**易错**: B 的 PTI 是 0 (不是 $k$); 两边都要加那 1 个 Outer 帧; 别把 4100 KiB 写成 4.1 MB 就完事, 题面要 exact 值 (B 是 $4100\ \mathrm{KiB}$)。

**Answer**:

> **Process A (clustered).** The 1024 VPNs $0$–$1023$ all share $\mathrm{PDI} = 0$ ($\mathrm{PTI} = 0$–$1023$), so only one inner page table is needed:
> $$ 1\ \text{outer} + 1\ \text{inner} = 2\ \text{frames} = 8\ \mathrm{KiB}. $$
> **Process B (scattered).** The VPNs $k \times 1024$ ($k = 0,\dots,1023$) have $\mathrm{PDI} = k$ and $\mathrm{PTI} = 0$, i.e. each of the 1024 pages falls in a different PDI, so 1024 inner page tables are allocated:
> $$ 1\ \text{outer} + 1024\ \text{inner} = 1025\ \text{frames} = 4100\ \mathrm{KiB}. $$
> Both processes store the same 4 MiB of data, yet B's page tables are $4100/8 = 512.5$ times larger. The cost of a two-level table is driven by the number of distinct **PDIs** that contain a valid page, not by the amount of data.

### (c)(2)

**说明**: 一个 Inner 节点覆盖 $\mathrm{PTI}=0..1023$ 共 1024 个虚拟页, 它一旦分配就是整整 4 KiB, 所以「要不要新 Inner 帧」的分界就是「有没有跨出当前 PDI」。栈现有 $\mathrm{PTI}=1014..1023$; 向下增长即 PTI 递减, 还可用 $1014,1013,\ldots,0$ 共 **1014** 个空项。第 1015 页起落到 $\mathrm{PDI}=1022$ 的 $\mathrm{PTI}=1023$, 要新 Inner 帧。

Code (PTI 0–3) 与 Heap (PTI 4–1018) 都在 PDI 0, 与 PDI 1023 的栈相隔约 $1023 \times 1024 \approx 2^{20}$ 个页 (整个堆距栈约 4 GiB), 本题用不到, 是干扰信息。

**Answer**:

> The inner page table for $\mathrm{PDI}=1023$ is a full 4 KiB frame with 1024 entries covering $\mathrm{PTI} = 0\dots1023$. The stack currently occupies $\mathrm{PTI} = 1014\dots1023$, i.e. 10 entries, so the entries $\mathrm{PTI} = 0\dots1013$ are still free:
> $$ 1014\ \text{entries} = 1014\ \text{pages}. $$
> The stack can therefore grow downward by **1014 more pages** without leaving this inner page table. Its 1015th additional page would map into $\mathrm{PDI} = 1022,\ \mathrm{PTI} = 1023$, which has no inner page table yet, and at that point the OS must allocate a new inner page table frame. (The code segment and heap live in $\mathrm{PDI}=0$, about $1023 \times 1024 \approx 2^{20}$ pages below the stack, so they are irrelevant here.)

---

## 3. File Systems (30 points)

**统一记号**: 总块数 $T$; inode 数 $D$; 因「一个数据块配一个 inode」, 数据块数也 $=D$; 块 4 KiB, inode 256 B, superblock 忽略。

### (a)

**说明**: 块数 $=$ 容量 $/$ 块大小 $=2^{40}\ \mathrm{B}/2^{12}\ \mathrm{B}=2^{28}$。注意 1 TiB 是 $2^{40}$ B (二进制), 不是 $10^{12}$ B (那是 1 TB), 若用 $10^{12}$ 会得 $244{,}140{,}625$ 块, 后面全部偏离。

**Answer**:

> With 1 TiB $= 2^{40}$ bytes and 4 KiB $= 2^{12}$ byte blocks,
> $$ T = \frac{2^{40}}{2^{12}} = 2^{28} = 268{,}435{,}456\ \text{disk blocks}. $$

### (b)

**说明**: 每块装 $4096/256 = 16$ 个 inode, 故 inode 表 $=\lceil D/16 \rceil$ 块; 题设 $D$ 为 2 的幂, 整除, 即 $D/16$。

**Answer**:

> Each 4 KiB block holds $4096/256 = 16$ inodes, therefore the inode table needs
> $$ \left\lceil \frac{D}{16} \right\rceil = \frac{D}{16}\ \text{blocks} $$
> (the ceiling is exact for the power-of-two values of $D$ used below).

### (c)

**说明**: inode bitmap 每个 inode 1 bit: $D$ bit $=D/8$ 字节; 每块 $4096\ \mathrm{B}=32768$ bit, 故 $D/32768$ 块。

**Answer**:

> The inode bitmap needs one bit per inode, i.e. $D$ bits $= D/8$ bytes. One 4 KiB block holds $8 \times 4096 = 32{,}768$ bits, so
> $$ \left\lceil \frac{D}{32{,}768} \right\rceil = \frac{D}{32{,}768}\ \text{blocks}. $$

### (d)

**说明**: data bitmap 是 1 bit / **数据块**; 数据块数 $=D$ (一块一 inode), 所以占 $D$ bit, 与 (c) 同形: $D/32768$ 块。若误用总块数 $T$ 当数据块数, 会和 (b)(c) 的 $D$ 不自洽。

**Answer**:

> The data block bitmap needs one bit per data block. Because there is one inode per data block, the number of data blocks equals the number of inodes $D$, so the bitmap needs $D$ bits:
> $$ \left\lceil \frac{D}{32{,}768} \right\rceil = \frac{D}{32{,}768}\ \text{blocks}. $$

### (e)

**说明**: 三部分相加: $\dfrac{D}{16}+\dfrac{D}{32768}+\dfrac{D}{32768} =\dfrac{2048D+D+D}{32768}=\dfrac{2050D}{32768}=\dfrac{1025D}{16384}$。直觉核对: inode 表等于「每块 1 个 256 B inode」即总量的 $1/16$, 两个 bitmap 合起来 $\approx 1/16384$, 所以元数据 $\approx 6.25\%$。

**Answer**:

> Adding the three components,
> $$ M(D) = \frac{D}{16} + \frac{D}{32{,}768} + \frac{D}{32{,}768} = \frac{2048D + D + D}{32{,}768} = \frac{2050D}{32{,}768} = \frac{1025D}{16{,}384}\ \text{blocks}. $$
> Most of the overhead is the inode table ($1024/1025$ of the total); the two bitmaps together add only $2/2050 \approx 0.1\%$.

### (f)

**说明**: 两种口径都对, 必须在答案里写清用了哪一种。

- **口径 A (题面最可能的预期, 把总块数当作数据块数上界)**: 令 $D = T = 2^{28}$。则
  inode 表 $=2^{28}/16=16{,}777{,}216$ 块 $=64\ \mathrm{GiB}$;
  inode bitmap $=$ data bitmap $=2^{28}/32768=8192$ 块;
  合计 $=16{,}793{,}600$ 块 $=64.06\ \mathrm{GiB}$;
  占比 $=\dfrac{16{,}793{,}600}{268{,}435{,}456}=\dfrac{1025}{16384}=6.2561\%\approx 6.26\%$。
- **口径 B (严格自洽)**: 元数据本身也占块, 故 $T = D + \frac{1025D}{16384} = \frac{17409D}{16384}$,
  $D=\frac{16384}{17409}T\approx252{,}630{,}622$ 个 inode;
  元数据 $=\frac{1025D}{16384}\approx15{,}804{,}833$ 块 $\approx 60.29\ \mathrm{GiB}$;
  占比 $=\frac{1025}{17409}=5.8878\%\approx5.89\%$。

两版都 ≈6%, 差别来自「$D$ 是否把元数据占的块扣除」。交稿写清假设即可; 若只能写一个, 用 **A** (题面说 "one inode per data block", 通常按 $D \approx T$ 处理)。

**易错**: 只给百分数不给 $D$ 的代入过程; 把 6.256% 写成 0.06256 而不乘 100; 分子用字节、分母用块。

**Answer A** (推荐, 假定 $D = T$):

> Taking the number of inodes (and hence data blocks) as $D = T = 2^{28} = 268{,}435{,}456$, the components are
> $$ \text{inode table} = \frac{D}{16} = 16{,}777{,}216\ \text{blocks}\ (= 64\ \mathrm{GiB}), $$
> $$ \text{inode bitmap} = \text{data bitmap} = \frac{D}{32{,}768} = 8192\ \text{blocks each}, $$
> $$ \text{metadata} = 16{,}777{,}216 + 8192 + 8192 = 16{,}793{,}600\ \text{blocks}. $$
> As a fraction of the $2^{28}$ blocks on the disk,
> $$ \frac{16{,}793{,}600}{268{,}435{,}456} = \frac{1025}{16{,}384} = 0.062561\ldots \approx 6.26\%. $$
> In absolute terms the metadata occupies $16{,}793{,}600 \times 4\ \mathrm{KiB} = 64.06\ \mathrm{GiB}$ out of 1 TiB. Note that the inode table alone accounts for $1/16 = 6.25\%$; the two bitmaps contribute only $0.006\%$ more.

**Answer B** (严格自洽解方程):

> If the metadata blocks are themselves counted as disk blocks, the self-consistency equation is
> $$ T = D + \frac{1025D}{16{,}384} = \frac{17{,}409}{16{,}384}D \;\Longrightarrow\; D = \frac{16{,}384}{17{,}409}\,T \approx 252{,}630{,}622\ \text{inodes}, $$
> so the metadata occupies
> $$ \frac{1025D}{16{,}384} \approx 15{,}804{,}833\ \text{blocks} \approx 60.29\ \mathrm{GiB}, $$
> and the percentage is
> $$ \frac{1025}{17{,}409} = 0.058878\ldots \approx 5.89\%. $$
> The two figures (6.26% and 5.89%) differ only in whether "total blocks" is treated as all blocks or as data blocks plus metadata; either is acceptable provided the assumption is stated.

---

## 交稿前自检

- [ ] Q1(a) 4096 页; Q1(c) 2047 页 / 2047 miss; Q1(d) 总访存 $8{,}384{,}512$、列 miss $2{,}096{,}128$、行 miss $\approx3070$、命中率 $\approx75\%$。
- [ ] Q1(e) 是否写出 $4B\le4096$、$2B\le256$ 两条约束并给出 $B$ (32 / 64 / 128 任选其一)?
- [ ] Q2 每个帧数都含那 1 个 Outer 帧 (2 / 1025 / 2 / 1025)?
- [ ] Q2(c)(2) 是否说明 1014 的来源 (1024 − 10) 并排除 Code/Heap 干扰?
- [ ] Q3 六问的单位 (块 / KiB / %), 以及 (f) 的 $D$ 口径是否写明?
- [ ] 每题是否都有中文**说明** + 英文**Answer** (可交正文)?
