# OSTEP Ch.17 — Free-Space Management: 空闲空间管理

- **来源**: `Lec/Lec11 segmentation paging/OSTEP 17 free space management.pdf` (18 页; 原书 `vm-freespace.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec11 segmentation paging/Lec11 segmentation paging.pdf` p.14–p.18 (free list 与 best/worst/first/next fit)
- **原书**: OSTEP Ch.17, §17.1–§17.5
- **必读范围 (Required Readings)**: **§17.1 与 §17.3**; §17.2 是策略所依赖的机制 (本讲义照样讲全, 因为考试会问 header 地址算术), §17.4 属扩展
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf
- **本章 Figure**: 17.1–17.8 (共 8 张, 全部讲解)
- **本章教材代码**: `header_t` (Fig 17.2), `free()` 的指针算术片段, `node_t`, `mmap` 初始化堆的 3 行 — **原文入库并逐行加注**; 另外按书中假设补出两个可编译程序: `heap_walk.c` (复现 Fig 17.3–17.7 的全部地址) 与 `freelist.c` (复现 §17.3 的 best/worst/first-fit 结果), 都是"能算对数字"的版本.

> 一句话: 空闲空间管理在**变长块**下变难 — 空闲区被切成大小不一的碎块, 于是**总的空闲量够, 却没有单块够大**, 这就是**外部碎片 (external fragmentation)**. 机制是**分割 (splitting)** 与**合并 (coalescing)**, 元数据是**块头 (header)** 与**空闲链表 (free list)**; 策略是 **best/worst/first/next fit**, 没有一个总能赢; 真正的出路是**固定块大小** (分页).

---

## 0. 一页速览

| 节 | 页码 | 主题 | 关键点 |
|---|---|---|---|
| 开篇 | p.1 | 问题 | 20 字节空闲碎成两块 10, 请求 15 失败; 固定块大小则管理极简 |
| §17.1 | p.2–3 | 假设 | `malloc/free` 接口; `free` 不给大小 ⇒ 必须有 header; 不可搬移 ⇒ 不能紧凑 |
| §17.2 | p.3–4 | 分割/合并 | 30 字节堆; 请求 1 字节 → `addr:21,len:9`; `free(10)` 不合并 → 三块 10, 请求 20 失败 |
| §17.2 | p.5 | 块头 | `header_t{int size; int magic;}`; `free(ptr)` 里 `(header_t*)ptr - 1` |
| §17.2 | p.6 | 内嵌空闲链表 | `node_t{int size; node_t *next;}`; 链表节点**放在空闲块自己里面** |
| §17.2 | p.6–10 | 4 KB 堆走一遍 | 4088 → 3980 → 3872 → 3764; `free(16500)` 后链表有 2 项 |
| §17.2 | p.11 | 堆增长 | 失败返回 `NULL`; 或 `sbrk` 请 OS 扩堆 |
| §17.3 | p.11–13 | 四种策略 | best / worst / first / next fit; 例: 10, 30, 20 请求 15 |
| §17.4 | p.13–15 | 其他方案 | 分离链表 (segregated), slab, 伙伴 (buddy), 树结构, 多核分配器 |
| §17.5 | p.15–16 | 小结 | 权衡; 没有普适最优; 了解负载才能调好 |

---

## 1. 开篇: 从"固定大小"到"变长" (p.1)

管理空闲空间本来可以很**简单**: 只要你管的**空间被切成固定大小的单元**, 就只需维护一个**这些单元的列表**; 客户要一个, 返回表头第一个即可. 这就是后面**分页 (paging)** 的世界.

**变难的地方**是空闲空间由**大小不一的单元**组成. 这出现在两类地方:

1. **用户级内存分配库**: `malloc()` 与 `free()` 管理的**堆 (heap)**;
2. **OS 自己**: 用**分段 (segmentation)** 实现虚拟内存时, 管理物理内存中的**变长段**.

两种情形的问题同名:

> **定义 (外部碎片, external fragmentation)**: 空闲空间被切成**许多不同大小的小块**, 因而**碎片化 (fragmented)**; 后续请求可能**失败**, 因为没有**单块连续空间**能满足请求, **尽管空闲总量超过请求大小**.

书里的最小例子 (p.1 的图):

```
地址:  0        10        20        30
       [  free  ][  used  ][  free  ]
        len 10    len 10     len 10
```

- **空闲总量** $= 20$ 字节;
- 但碎成两块, 各 10 字节;
- **请求 15 字节 ⇒ 失败**, 尽管 $20 > 15$.

> **CRUX: HOW TO MANAGE FREE SPACE (如何管理空闲空间)**
> How should free space be managed, when satisfying variable-sized requests? What strategies can be used to minimize fragmentation? What are the time and space overheads of alternate approaches?

---

## 2. §17.1 假设 (p.2–3)

本书主要借**用户级内存分配库**的历史来讲 (Wilson 的综述 [W+95] 近 80 页, 书里说"你真得很有兴趣才读得下去").

### 2.1 接口

```c
// 原书 §17.1 的接口 (与标准库同名; 这里是分配器要实现的两个函数)
void *malloc(size_t size);   // 入口: 请求字节数; 返回: 至少 size 字节的区域的首地址, 失败返回 NULL
void free(void *ptr);        // 入口: 先前 malloc 返回的指针; 返回: 无
```

**接口里藏着一个硬要求**:

> **`free()` 不接收大小参数**. 用户释放空间时**不会告诉库这块有多大**; 所以库必须能在**只拿到一个指针**的情况下, **自己算出**这块内存有多大. 办法就是后面的 **header**.

**定义 (堆, heap)**: 分配库管理的这段空间在历史上叫 **heap**. 管理堆中空闲空间的通用数据结构是某种 **空闲链表 (free list)**: 它含有指向**所有空闲块**的引用. 注意: 它**不必真是链表**, 只要是一种能追踪空闲空间的数据结构即可 (后面 §17.4 会看到树, 位图等).

### 2.2 两种碎片

| 类型 | 定义 | 例 |
|---|---|---|
| **外部碎片 (external fragmentation)** | 空闲块**之间**的空洞太小, 单块不够满足请求 | 20 字节碎成 10+10, 请求 15 失败 |
| **内部碎片 (internal fragmentation)** | 分出去的块**比请求的大**, 块**内部**多出来的部分被浪费 | 请求 7 字节 → 给 8 字节 (2 的幂对齐) |

本章**主要关心外部碎片** — 它更有意思, 也更难. (内部碎片在分页, 伙伴算法里会回来.)

### 2.3 不可搬移 ⇒ 不能紧凑

> **假设**: **内存一旦交给客户, 就不能被搬到别处**.
> 理由: 程序 `malloc()` 拿到指针后, 这块区域本质上**归程序所有** (库不能移动它), 直到程序用 `free()` 还回来. 更根本地: 一旦把指针交给 C 程序, 就很难找出**所有**指向该区域的引用 — 它们可能藏在别的变量里, 甚至**藏在寄存器里**.

**推论**: 分配器**做不到紧凑 (compaction)**, 而紧凑本来是打碎片的有效手段.

> **对照**: OS 在**分段**里**可以**做紧凑 (Ch.16 §16.6) — 因为 OS 能控制段寄存器, 且知道所有引用 (段基址). 这是「库」与「OS」在同一问题上的关键差别.
> **例外**: 强类型 + 垃圾回收的语言里, 运行时**能**找到所有引用, 于是**可以**紧凑.

### 2.4 一块连续, 大小固定

**假设**: 分配器管理**一块连续**的字节区域; 虽然它**可以**请 OS 扩这块区域 (用户库通常调 `sbrk`), 但为简单起见, 本章假设其大小**在整个生命周期固定**.

---

## 3. §17.2 底层机制 (p.3–11)

先讲机制, 再讲策略. 机制三件:

1. **分割 (splitting)** 与 **合并 (coalescing)**;
2. **块头 (header)**: 快速, 较容易地**追踪已分配区域的大小**;
3. **在空闲空间内部构造链表**: 追踪**哪些是空闲的**.

### 3.1 分割与合并: 30 字节堆

书里的 30 字节堆:

```
地址:  0        10        20        30
       [  free  ][  used  ][  free  ]
```

对应的空闲链表 (两项):

```
head -> {addr:0, len:10} -> {addr:20, len:10} -> NULL
```

- 请求 $>10$ 字节: **失败** (返回 `NULL`), 没有单块够大;
- 请求**正好 10** 字节: 两块任一都能服务;
- 请求 **1** 字节: 触发 **分割**.

#### 分割 (splitting)

**定义 (分割)**: 找到一个能满足请求的空闲块, 把它**切成两块**: 第一块**返回给调用者**, 第二块**留在链表上**.

设分配器用**第二块** (地址 20, 长 10) 服务 1 字节请求:

```
head -> {addr:0, len:10} -> {addr:21, len:9} -> NULL
```

- `malloc()` 返回 **20** (那 1 字节分配区的地址);
- 链表**基本不变**, 只是空闲区现在从 **21** 开始, 长度变成 **9**;
- 分割在"请求比任何空闲块都小"时总会被用到.

#### 合并 (coalescing)

同一块 30 字节堆, 现在应用 `free(10)` 归还中间那块. **如果不多想, 直接挂回链表**, 会得到:

```
head -> {addr:10, len:10} -> {addr:0, len:10} -> {addr:20, len:10} -> NULL
```

**问题**: 整个堆现在**全是空闲**的, 但看起来被分成**三个 10 字节块**. 于是用户请求 **20 字节**时, 简单的链表遍历**找不到**这样的块, 返回失败 — 明明是 30 字节的空堆!

**定义 (合并)**: 归还一个空闲块时, **仔细看它的地址与相邻块**, 若新释放的空间**紧挨着**一个 (或像本例两个) 已有空闲块, 就把它们**并成一个更大的空闲块**.

合并后:

```
head -> {addr:0, len:30} -> NULL
```

这正是**任何分配发生之前**的堆的样子. 有了合并, 分配器就能更好地**保证大块连续空闲区**可用.

> **手算要点**: 合并判定是**按地址相邻**, 不是按链表相邻. 地址 $a$ 的块长 $\ell$, 其右邻从 $a+\ell$ 开始; 只有 $a+\ell$ 恰是某个空闲块起点时才合并. 这也是「链表按地址排序 (address-ordered) 更容易合并」的原因 (§17.3).

### 3.2 追踪已分配区域的大小: header

`free(void *ptr)` 没有 size 参数, 所以 malloc 库必须**从指针**推知大小. 做法: 在**交给用户的块之前**存一小段额外信息.

**Figure 17.1 (An Allocated Region Plus Header)**: 用户拿到 `ptr`, `ptr` **之前**紧挨着一个 **header**. 例: `ptr = malloc(20);` 分配 20 字节.

**Figure 17.2 (Specific Contents Of The Header)**: header 里最小要有**大小**; 还可以有**加速释放的指针**, **做完整性检查的魔数 (magic number)** 等. 书里假设的简单 header (原文):

```c
// 原书 §17.2: 分配块的块头
typedef struct {
    int size;    // 本块可供用户使用的字节数 (不含块头本身)
    int magic;   // 魔数, 例如 1234567, 用于 free 时做完整性检查
} header_t;
```

于是 `free(ptr)` 里用**简单指针算术**找到 header 起点 (原文):

```c
// 原书 §17.2: free 的开头几行
void free(void *ptr) {
    header_t *hptr = (header_t *) ptr - 1;   // 指针回退一个 header_t, 不是回退一个字节
    ...
```

**逐行解读**:

| 行 | 含义 |
|---|---|
| `(header_t *) ptr` | 把用户指针看成 `header_t *`, 于是 `ptr - 1` 的单位是 **`sizeof(header_t)` 字节** |
| `- 1` | 回退**一个 header_t**, 正好落在 header 起点 (`hptr`) |
| `assert(hptr->magic == 1234567)` | (书中接着的检查) 魔数不符 ⇒ 指针非法, 立刻暴露 |
| 总大小 $=$ header $+$ 用户区 | **关键细节**: 空闲区大小 = header 大小 + 用户区大小 |

> **必须记住的算术**: 用户请求 $N$ 字节时, 库**不是**去找大小为 $N$ 的空闲块, 而是找 **$N + \text{sizeof(header)}$**. 书里用 8 字节 header (两个 `int`): 请求 100 ⇒ 实际切 **108** 字节.
> 这也解释了「为什么 `sizeof(header_t)` 会出现在搜索条件里」— 它是**每次分配都要付的固定开销**, 请求越小, 相对开销越大.

**命题 17.1 (从用户指针反推 header 与块范围)**
**假设**: header 大小 $h$ 字节, 用户区从 `ptr` 开始, 长 $N$ (即 `hptr->size == N`); 该块占据 `[hptr, hptr + h + N)`.
**结论**: `hptr = ptr - h`; 该块字节长 $h+N$; 若 $h=8, N=100$, 则块长 108, 且 `ptr` 之后 100 字节, 之前 8 字节都属于这一块.
**证明**: `(header_t*)ptr - 1` 在字节上等于 `ptr - sizeof(header_t) = ptr - h`, 即 `hptr`. 块的范围就是「header 起点到用户区末尾」, 长 $h+N$. 书里 Fig 17.4 的 108 与 Fig 17.6 的 `16500 = 16384 + 108 + 8` 都是这个式子. $\blacksquare$

### 3.3 把空闲链表嵌进空闲空间里

前面把空闲链表当成**抽象实体**. 但**怎么把链表建在空闲空间内部**?

> 在普通链表里, 要新节点就 `malloc()` 一个 — 但在**分配器内部你不能再调 `malloc`**! 所以只能**把链表节点放进空闲块自己里面**.

**节点定义 (原文)**:

```c
// 原书 §17.2: 空闲链表的节点 (放在空闲块内部)
typedef struct __node_t {
    int size;                 // 本空闲块可提供的字节数 (不含节点头)
    struct __node_t *next;    // 下一个空闲块节点
} node_t;
```

**初始化 4 KB 堆 (原文)**:

```c
// mmap() returns a pointer to a chunk of free space
node_t *head = mmap(NULL, 4096, PROT_READ|PROT_WRITE,
                    MAP_ANON|MAP_PRIVATE, -1, 0);
head->size = 4096 - sizeof(node_t);
head->next = NULL;
```

**逐行解读**:

| 行 | 含义 |
|---|---|
| `mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_ANON|MAP_PRIVATE, -1, 0)` | 向 OS 要 4 KB **匿名 (anonymous)**, **私有 (private)** 映射作为堆; 返回起始地址 |
| `head->size = 4096 - sizeof(node_t)` | 第一个空闲块的大小要**扣掉节点自身的 8 字节** ⇒ 4088 |
| `head->next = NULL` | 只有一个空闲块 |

**结果 (Fig 17.3)**: 堆里只有**一个**空闲块, `size = 4088`, `next = 0`; 假设 `head` 在虚拟地址 **16 KB = 16384**.

> **为什么是 4088 而不是 4096**: 链表节点的 `size` 字段只记**用户可以用的**字节, 节点头 (8 字节) 是**元数据开销**, 不算在 size 里. 这个约定贯穿全章, 也是**所有地址算术题的坑**.

### 3.4 一次分配后的堆 (Fig 17.4)

请求 **100** 字节:

1. 找到唯一够大的空闲块 (4088);
2. **分割**成两块: 一块**够服务请求** (含 header), 一块是**剩余空闲**;
3. 假设 header 8 字节 ⇒ 实际切走 **108** 字节;
4. `malloc` 返回指向用户区的指针 (`ptr`), 并在**紧邻之前**塞好 header;
5. 剩下的空闲节点缩到 $4088 - 108 = \mathbf{3980}$ 字节.

```
[16384] header: size=100, magic=1234567   <- hptr
[16392] 用户区 100 字节                    <- ptr
[16492] free node: size=3980, next=0
```

### 3.5 三次分配后 (Fig 17.5)

再分配两次 100 字节:

| 块 | header 地址 | 用户指针 | 大小 (含 header) |
|---|---|---|---|
| 第 1 块 | `16384` | `16392` | 108 |
| 第 2 块 | `16492` | `16500` | 108 |
| 第 3 块 | `16600` | `16608` | 108 |
| 剩余空闲 | `16708` | — | `3764` |

- 堆**前 324 字节** ($3 \times 108$) 已被分配, 于是里面能看到**三个 header** 与**三个 100 字节用户区**;
- 空闲链表仍然"没意思": 只有**一个**节点 (`head`), 只是大小变成 $4088 - 324 = \mathbf{3764}$;
- 校验地址: $16384 + 324 = 16708$ ✓.

### 3.6 释放中间那块: `free(16500)` (Fig 17.6)

应用归还**中间**那块: `free(16500)`.

**16500 是怎么来的**: 区域起点 `16384`, 加上**前一块的 108**, 再加**本块的 header 8 字节**:

$$
16384 + 108 + 8 = 16500.
$$

库立刻算出空闲区大小 (header 里的 `size` = 100, 加上 header 8 = 108), 然后把空闲块**插回链表**. 假设**头插 (insert at head)**:

```
head -> [16492] size=100, next=16708   (刚释放的中间块)
        [16708] size=3764, next=0      (原来的大空闲块)
```

现在链表**终于有两项**了, 而且**空闲空间是碎的** — 不幸但常见.

### 3.7 再释放剩下两块: 不合并的后果 (Fig 17.7)

假设把**最后两个在用块**也释放. **若不合并**, 会得到 Fig 17.7 那种"一团乱":

- 堆里每个 100 字节块都变成了**空闲链表节点** (size=100, next 指向下一个空闲节点);
- 最大那块 3764 仍是链表里的一项;
- 于是**整块 4 KB 都空闲**, 却被切成 **4 个节点**, 看起来"碎片化"了 — 其实**并没有外人占用**.

**为什么**: 简单地把新空闲块挂到链表头上, **完全没有做合并**.

**解法**: 遍历链表, **合并相邻块**; 做完之后, 堆**重新变成一整块** (一个 4088 字节的节点).

> **Fig 17.7 的 next 值说明**: 图中三个 100 字节节点的 `next` 分别写成 `16492 / 16708 / 16384`, 这只是**头插**在某个具体释放顺序下的产物; 换一个释放顺序, 这些数字就会变. **做题时按你假设的释放顺序推链**, 关键结论只有两条: (1) 没有合并 ⇒ 4 个节点同时存在; (2) 合并之后 ⇒ 回到 1 个 4088 的节点.

### 3.8 完整程序 `heap_walk.c`: 复现 Fig 17.3–17.7

书里的 4 KB 堆走位全靠**地址算术**, 非常适合用程序核对. 下面按书里的假设 (header 8 字节, 节点 8 字节) 写一个能**打印每一步链表**的小程序; 空闲链表**按地址排序** (这正是 §17.3 推荐的做法), 于是"相邻"就等于"链表里挨着", 合并只需看前后两个节点.

> **64 位机器的坑**: 书里假设 32 位环境 (指针 4 字节), 所以 `node_t` 是 8 字节. 在 64 位机器上 `sizeof(node_t)` 会变成 16, 数字就全不对了. 为**可复现**, 下面用 **32 位偏移 (`uint32_t`) 代替指针**, `NULL` 记为 0, 这样结构体恰好 8 字节.

```c
// heap_walk.c -- 复现 OSTEP Ch.17 Fig 17.3-17.7 的堆走位 (32 位模型)
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define HEAP_BASE 16384u   // 书中假设的堆起始虚拟地址 (16 KB)
#define HEAP_SIZE 4096u    // 4 KB
#define HDR       8u       // 块头大小: int size + int magic
#define MAGIC     1234567

typedef struct { uint32_t size; uint32_t magic; } header_t;   // Fig 17.2 的块头
typedef struct { uint32_t size; uint32_t next; }  node_t;     // 空闲节点, next=0 表示 NULL

static uint8_t  heap[HEAP_SIZE];   // 堆本体; 真实程序里由 mmap 得到
static uint32_t head;              // 空闲链表头 (绝对地址; 0 = 空)

static node_t *node_at(uint32_t p) { return (node_t *)&heap[p - HEAP_BASE]; }

static void dump(const char *tag) {                 // 打印整条空闲链表
    printf("%-26s :", tag);
    for (uint32_t p = head; p != 0; p = node_at(p)->next)
        printf(" [%u size=%u]", p, node_at(p)->size);
    printf("\n");
}

// 按地址有序插入一个空闲块; coalesce=1 时顺便与前后邻块合并
static void insert(uint32_t p, uint32_t size, int coalesce) {
    uint32_t prev = 0, cur = head;
    while (cur != 0 && cur < p) { prev = cur; cur = node_at(cur)->next; }  // 找个位置
    node_t *n = node_at(p);
    n->size = size; n->next = cur;                  // 填节点
    if (prev) node_at(prev)->next = p; else head = p;
    if (!coalesce) return;
    if (cur != 0 && p + HDR + n->size == cur) {     // 与后继相邻: 合并
        n->size += HDR + node_at(cur)->size;
        n->next  = node_at(cur)->next;
    }
    if (prev != 0 && prev + HDR + node_at(prev)->size == p) {   // 与前驱相邻: 合并
        node_t *pv = node_at(prev);
        pv->size += HDR + n->size;
        pv->next  = n->next;
    }
}

// 首次适配分配: 切出 HDR + n 字节, 返回用户指针 (失败 NULL)
static void *alloc(uint32_t n) {
    uint32_t prev = 0;
    for (uint32_t p = head; p != 0; prev = p, p = node_at(p)->next) {
        if (node_at(p)->size < n + HDR) continue;   // 要找 n + header, 不是 n
        uint32_t rest = node_at(p)->size - (n + HDR);   // 切剩多少
        uint32_t next = node_at(p)->next;               // 先存 next: 写块头会盖掉它
        header_t *h = (header_t *)&heap[p - HEAP_BASE];
        h->size = n; h->magic = MAGIC;                  // 写块头
        if (rest >= HDR) {                              // 剩得下一个节点
            node_t *nn = node_at(p + HDR + n);
            nn->size = rest; nn->next = next;
            if (prev) node_at(prev)->next = p + HDR + n; else head = p + HDR + n;
        } else {                                        // 剩不下: 整块给出
            if (prev) node_at(prev)->next = next; else head = next;
        }
        return (void *)&heap[(p + HDR) - HEAP_BASE];
    }
    return NULL;
}

// 释放: 由用户指针反推块起点, 从块头取回 size, 再插回链表
static void release(uint32_t user, int coalesce) {
    uint32_t p = user - HDR;
    insert(p, ((header_t *)&heap[p - HEAP_BASE])->size, coalesce);
}

// 把堆重置成 Fig 17.3 的初始状态
static void reset(void) {
    memset(heap, 0, sizeof(heap));
    head = HEAP_BASE;
    node_at(head)->size = HEAP_SIZE - HDR;   // 4096 - 8 = 4088
    node_at(head)->next = 0;
}

static void run(int coalesce) {
    reset();
    printf("%s\n", coalesce ? "== with coalescing ==" : "== no coalescing ==");
    dump("init");                                   // Fig 17.3
    uint32_t p1 = (uint32_t)((uint8_t *)alloc(100) - heap) + HEAP_BASE;
    dump("alloc(100) #1");                          // Fig 17.4
    uint32_t p2 = (uint32_t)((uint8_t *)alloc(100) - heap) + HEAP_BASE;
    dump("alloc(100) #2");
    uint32_t p3 = (uint32_t)((uint8_t *)alloc(100) - heap) + HEAP_BASE;
    dump("alloc(100) #3");                          // Fig 17.5
    printf("users: p1=%u p2=%u p3=%u\n", p1, p2, p3);
    release(16500, coalesce); dump("free(16500)");  // Fig 17.6
    release(16608, coalesce); dump("free(16608)");
    release(16392, coalesce); dump("free(16392)");  // Fig 17.7 (不合并) / 合并后复原
}

int main(void) { run(0); printf("\n"); run(1); return 0; }
```

**运行输出 (先不合并, 再合并)**:

```
== no coalescing ==
init                       : [16384 size=4088]
alloc(100) #1              : [16492 size=3980]
alloc(100) #2              : [16600 size=3872]
alloc(100) #3              : [16708 size=3764]
users: p1=16392 p2=16500 p3=16608
free(16500)                : [16492 size=100] [16708 size=3764]
free(16608)                : [16492 size=100] [16600 size=100] [16708 size=3764]
free(16392)                : [16384 size=100] [16492 size=100] [16600 size=100] [16708 size=3764]

== with coalescing ==
init                       : [16384 size=4088]
alloc(100) #1              : [16492 size=3980]
alloc(100) #2              : [16600 size=3872]
alloc(100) #3              : [16708 size=3764]
users: p1=16392 p2=16500 p3=16608
free(16500)                : [16492 size=100] [16708 size=3764]
free(16608)                : [16492 size=3980]
free(16392)                : [16384 size=4088]
```

**逐行核对书中数字**:

| 书中 | 程序 | 说明 |
|---|---|---|
| Fig 17.3 `size: 4088` | `[16384 size=4088]` | $4096-8$ |
| Fig 17.4 分配 108, 剩 3980 | `[16492 size=3980]` | $4088-108$ |
| Fig 17.5 剩 3764 | `[16708 size=3764]` | $4088-3\times108$ |
| Fig 17.5 `sptr = 16500` | `p2=16500` | $16384+108+8$ |
| Fig 17.6 中间块回链, next 是大块 | `[16492 size=100] [16708 size=3764]` | 无邻块可并 |
| Fig 17.7 不合并 ⇒ 4 个节点 | 第 4 行 4 个 `[...]` | $1+3$ |
| "heap will be whole again" | `[16384 size=4088]` | 合并后复原 |

**两次 `free(16608)` 的差别 (关键)**:

- **不合并**: 16600 的块 (100) 与 16708 的大块 (3764) 地址相邻 ($16600+8+100 = 16708$), 但没合并, 于是两者**同时**留在链表上;
- **合并**: 二者并成 $100+8+3764 = 3872$ 的块; 再与前驱 16492 (100) 并 ($16492+8+100=16600$), 得 $100+8+3872=\mathbf{3980}$. 最后一个 `free(16392)` 再并成 **4088** — 正好回到初始值.

**入口 / 返回值 / 与考点对应**:

| 项 | 内容 |
|---|---|
| 入口 | `alloc(n)`; `release(user_ptr, coalesce)`; 全局 `head` 为空闲链表头 |
| 返回 | `alloc` 返回用户指针, 失败 `NULL`; `release` 无返回 |
| 与 crux 对应 | 变长分配下的**分割 / 合并 / 块头地址算术** |
| 与 Final 对应 | "元数据已在内存时删一块要几次写回"这类**地址与块数**问题, 底层就是这个算术 |
| 与课件对应 | Lec11 p.14 的 free-list; p.13 的 coalescing |

**命题 17.2 (不合并 ⇒ 节点数 = 释放次数 + 1)**
**假设**: 初始 1 个空闲节点; 每次 `free` 插回链表但**不合并**; 已分配块互不相邻.
**结论**: 释放 $k$ 个块后链表有 $k+1$ 个节点; 只要还有已分配块, **最大空闲块不会变大**.
**证明**: 每次 `free` 新增 1 个节点, 且没有节点被删除 (合并才会删), 故节点数 $k+1$. 已分配块连同其 header 仍占据地址区间, 空闲区间的并集不变, 只是被切得更细, 所以最大单块仍是最初剩余的那块 (3764). 输出的第 4 行 (4 个节点) 与第 7 行 (1 个节点) 就是这个对比. $\blacksquare$

### 3.9 堆增长 (p.11)

最后一个机制: **堆用完怎么办**?

- **最简单**: **直接失败**, 返回 `NULL`. 书里说 "Don't feel bad! You tried, and though you failed, you fought the good fight." — 有些场合这确实是唯一选项.
- **传统做法**: 分配器**先要一小块堆**, 用完再向 OS **要更多**: 通常做一次系统调用 (多数 UNIX 是 **`sbrk`**), 然后从新空间里分配.

OS 处理 `sbrk` 的步骤:

1. 找到**空闲物理页**;
2. 把它们**映射进**请求进程的地址空间;
3. 返回**新堆的末尾** (新的 break);
4. 于是堆变大, 请求可以成功.

---

## 4. §17.3 基本策略 (p.11–13)

机制齐了, 看策略. 书里先给一个判断标准:

> **理想的分配器既快又少碎片**. 但不幸, 分配与释放请求的**序列可以任意** (由程序员决定), 所以**任何**特定策略遇到**错误输入**都可能表现很糟. 因此**不会**给出"最好"的方案, 只讲基本套路与**利弊**.

### 4.1 最佳适配 (best fit)

**规则**: 先遍历空闲链表, 找出所有**大于等于**请求大小的块; 在候选里返回**最小**的 (所以也可叫 **smallest fit**). 一趟遍历就够.

- **直觉**: 返回的块**尽量贴近**请求, 以减少浪费.
- **代价**: 朴素实现要做**穷尽搜索 (exhaustive search)**, 性能罚得厉害.
- **副作用**: 容易留下**很小的残块**, 这些小洞以后**谁都装不下**.

### 4.2 最差适配 (worst fit)

**规则**: 找**最大**的块, 切出请求量, **把剩下的大块**留在链表上.

- **直觉**: 尽量让空闲块**大**, 而不是像 best fit 那样留一堆小洞.
- **代价**: 同样要**全表搜索**, 开销大.
- **结果**: 多数研究表明**表现很差** — 碎片更多, 而且开销还高.

### 4.3 首次适配 (first fit)

**规则**: 找**第一个够大**的块, 切出请求量, 剩余留用.

- **优点**: **快** — 不必遍历全部空闲区.
- **缺点**: 有时会把**链表前部**污染成一堆小对象.
- **于是链表顺序成了问题**: 一种做法是 **按地址排序 (address-based ordering)**; 按地址排, **合并更容易**, 碎片也倾向更少.

### 4.4 下次适配 (next fit)

**规则**: 不总从链表头开始搜, 而是额外保存一个指针, 指向**上次找到的位置**, 从那里继续.

- **目的**: 让搜索**更均匀地散布**在整条链表上, 避免**链表头部被劈碎 (splintering)**.
- **性能**: 与 first fit **很像** — 同样避免了穷尽搜索.

### 4.5 书里的数值例 (必会手算)

**空闲链表三项, 大小 10, 30, 20** (忽略 header):

```
head -> [10] -> [30] -> [20] -> NULL
```

**请求 15**:

| 策略 | 选中的块 | 选后链表 | 搜索代价 |
|---|---|---|---|
| **best fit** | `20` (最小的够大者) | `10 -> 30 -> 5` | 全表 |
| **worst fit** | `30` (最大者) | `10 -> 15 -> 20` | 全表 |
| **first fit** | `30` (第一个够大者) | `10 -> 15 -> 20` | 到 30 就停 |
| **next fit** | 取决于上次位置; 若从 head 起, 同 first fit | 同上 | 少 |

**关键观察**:

1. 本例 **first fit 与 worst fit 结果相同** (都选 30), **差别只在搜索代价** — first fit 找到就停, 另两个要看完整条链.
2. **best fit 留下 5 字节残块** — 这就是它"制造小洞"的典型后果.
3. 换一个请求 (如 5) 或换一个链表顺序, 四者结果会**全都不同**. 所以考试题一定给**具体链表 + 具体请求 + 具体策略**.

### 4.6 程序 `freelist.c`: 四种策略 + 合并

下面把 §17.3 的四种策略写成一个小仿真器: 空闲区就是 **(地址, 长度)** 的数组 (与书里"忽略 header"的设定一致), 支持 `alloc`/`free`, 并在每次操作后打印链表.

```c
// freelist.c -- OSTEP Ch.17 §17.3 的四种策略仿真 (忽略 header, 与书中例题一致)
#include <stdio.h>
#include <string.h>

#define MAXB 16

typedef struct { int addr, len; } blk_t;   // 一块空闲区: 起始地址 + 长度

typedef struct {
    blk_t b[MAXB];
    int   n;          // 当前块数
    int   last;       // next fit 的上次位置 (数组下标)
} flist_t;

static void init(flist_t *f) { f->n = 0; f->last = 0; }

// 按地址插入一个新空闲区, 并合并相邻块 (按地址相邻, 与链表顺序无关)
static void insert(flist_t *f, int addr, int len) {
    int i = 0;
    while (i < f->n && f->b[i].addr < addr) i++;      // 找插入点, 保持按地址有序
    memmove(&f->b[i + 1], &f->b[i], (f->n - i) * sizeof(blk_t));
    f->b[i].addr = addr; f->b[i].len = len; f->n++;
    // 向右合并
    while (i + 1 < f->n && f->b[i].addr + f->b[i].len == f->b[i + 1].addr) {
        f->b[i].len += f->b[i + 1].len;
        memmove(&f->b[i + 1], &f->b[i + 2], (f->n - i - 2) * sizeof(blk_t));
        f->n--;
    }
    // 向左合并
    if (i > 0 && f->b[i - 1].addr + f->b[i - 1].len == f->b[i].addr) {
        f->b[i - 1].len += f->b[i].len;
        memmove(&f->b[i], &f->b[i + 1], (f->n - i - 1) * sizeof(blk_t));
        f->n--; i--;
    }
}

// 分配: policy = 0 BEST, 1 WORST, 2 FIRST, 3 NEXT
static int alloc(flist_t *f, int len, int policy) {
    int pick = -1;
    if (policy == 0) {                          // BEST: 够大的里面最小的
        for (int i = 0; i < f->n; i++)
            if (f->b[i].len >= len && (pick < 0 || f->b[i].len < f->b[pick].len)) pick = i;
    } else if (policy == 1) {                   // WORST: 最大的
        for (int i = 0; i < f->n; i++)
            if (f->b[i].len >= len && (pick < 0 || f->b[i].len > f->b[pick].len)) pick = i;
    } else if (policy == 2) {                   // FIRST: 第一个够大的
        for (int i = 0; i < f->n; i++) if (f->b[i].len >= len) { pick = i; break; }
    } else {                                    // NEXT: 从上次位置继续找, 绕回
        for (int k = 0; k < f->n; k++) {
            int i = (f->last + k) % f->n;
            if (f->b[i].len >= len) { pick = i; break; }
        }
    }
    if (pick < 0) return -1;                    // 无合适块
    int addr = f->b[pick].addr;
    f->b[pick].addr += len; f->b[pick].len -= len;   // 前部给出去, 后部留下
    if (f->b[pick].len == 0) {                       // 刚好用完: 删节点
        memmove(&f->b[pick], &f->b[pick + 1], (f->n - pick - 1) * sizeof(blk_t));
        f->n--;
    }
    f->last = (pick < f->n) ? pick : 0;         // 防止删除节点后越界
    return addr;                                // 返回分配到的地址
}

static void dump(const char *tag, flist_t *f) {
    printf("%-28s :", tag);
    for (int i = 0; i < f->n; i++) printf(" [addr=%d len=%d]", f->b[i].addr, f->b[i].len);
    printf("\n");
}

int main(void) {
    const char *name[4] = { "BEST", "WORST", "FIRST", "NEXT" };
    for (int p = 0; p < 4; p++) {
        flist_t f; init(&f);
        // 三段空闲 0-10, 20-50, 60-80, 中间留出 10-20 与 50-60 的"在用"区
        // (绝不能相邻, 否则 insert 会自动合并, 就复现不出书里的三个独立块了)
        insert(&f, 0, 10); insert(&f, 20, 30); insert(&f, 60, 20);
        char tag[64];
        snprintf(tag, sizeof(tag), "%s: before", name[p]); dump(tag, &f);
        int a = alloc(&f, 15, p);
        snprintf(tag, sizeof(tag), "%s: alloc(15) -> %d", name[p], a); dump(tag, &f);
        printf("\n");
    }
    // 合并演示: 30 字节堆, free(10) 之后应当只剩 [addr=0 len=30]
    flist_t g; init(&g);
    insert(&g, 0, 10);                      // 左空闲
    int used = 10;                          // 中间 10 字节在用
    insert(&g, 20, 10);                     // 右空闲
    dump("coalesce: before", &g);
    printf("used block at %d\n", used);
    insert(&g, 10, 10);                     // free(10): 与左右都相邻
    dump("coalesce: after free(10)", &g);
    return 0;
}
```

**运行输出**:

```
BEST: before                 : [addr=0 len=10] [addr=20 len=30] [addr=60 len=20]
BEST: alloc(15) -> 60        : [addr=0 len=10] [addr=20 len=30] [addr=75 len=5]

WORST: before                : [addr=0 len=10] [addr=20 len=30] [addr=60 len=20]
WORST: alloc(15) -> 20       : [addr=0 len=10] [addr=35 len=15] [addr=60 len=20]

FIRST: before                : [addr=0 len=10] [addr=20 len=30] [addr=60 len=20]
FIRST: alloc(15) -> 20       : [addr=0 len=10] [addr=35 len=15] [addr=60 len=20]

NEXT: before                 : [addr=0 len=10] [addr=20 len=30] [addr=60 len=20]
NEXT: alloc(15) -> 20        : [addr=0 len=10] [addr=35 len=15] [addr=60 len=20]

coalesce: before             : [addr=0 len=10] [addr=20 len=10]
used block at 10
coalesce: after free(10)     : [addr=0 len=30]
```

**与书对照**:

| 书中结果 | 程序 | 说明 |
|---|---|---|
| best fit 选 20, 剩 5 | `alloc(15) -> 60`, 剩 `len=5` | 地址 60 那块就是大小 20 的块 |
| worst fit 选 30, 剩 15 | `alloc(15) -> 20`, 剩 `len=15` (地址 35) | 30 减 15 |
| first fit 与 worst 同结果 | 同 | 只是搜索提前结束 |
| 合并后 `addr:0 len:30` | `[addr=0 len=30]` | §17.2 的三个 10 |

**入口 / 返回值 / 考点对应**:

| 项 | 内容 |
|---|---|
| 入口 | `alloc(f, len, policy)`: 链表 + 请求长度 + 策略编号 (0 BEST, 1 WORST, 2 FIRST, 3 NEXT) |
| 返回 | 分配到的**地址**; 无合适块返回 `-1` (对应 `NULL`) |
| 副作用 | 命中块**前部切出** `len`, 剩余长度留表; `len == 0` 时删节点 |
| 与 crux 对应 | 同一空闲空间, **策略不同结果不同**; 都能算, 但没有一个总能赢 |
| 与 Final 对应 | 页替换/分配策略类手算题的同一套流程: 选块 → 切分 → 更新结构 |

**命题 17.3 (best fit 的剩余量最小, 但可能更碎)**
**假设**: 空闲块集合 $S$, 请求 $n$, 存在 $s\in S$ 使 $s\ge n$; best fit 选 $s^\*= \min\{s\in S: s\ge n\}$.
**结论**: best fit 本次**剩余** $s^\*-n = \min_{s\ge n}(s-n)$ 最小; 但被选中的块从此只留下 $s^\*-n$, 而 worst fit 留下的是最大剩余, 可能以后还能服务较大请求.
**证明**: 由 $s^\*$ 的定义, 对任意可行 $s$ 有 $s^\*-n \le s-n$, 故剩余最小. 反例说明"最小剩余"不等于"最好": 书里 10/30/20 + 请求 15 ⇒ best fit 留 5, 这个 5 之后**任何** $\ge 6$ 的请求都服务不了; 而 worst fit 留 15, 还能服务 15 的请求. $\blacksquare$

---

## 5. §17.4 其他方案 (p.13–15)

### 5.1 分离链表 (segregated lists)

**做法**: 若某应用有**一个 (或少数几个) 常用大小**, 就为该大小**单独维护一条链表**; 其余请求转给**通用分配器**.

- **好处**: 该大小的请求**几乎不会碎片化** (块都一样大), 且**服务极快** (不用复杂搜索);
- **新问题**: 该给这个专用池**多少内存**? 给多了浪费, 给少了不灵.

**slab 分配器 (slab allocator)** [B94] (Jeff Bonwick, 为 Solaris 内核设计) 的处理:

- 内核启动时为**常用内核对象** (锁, 文件系统 inode 等) 分配若干 **对象缓存 (object cache)**;
- 每个缓存就是**某一大小的分离空闲链表**, 快速服务分配/释放;
- 缓存**空闲不足**时, 向通用分配器要**若干个 slab** (大小是页大小的倍数, 且是对象大小的倍数);
- 反过来, 当某个 slab 里**所有对象的引用计数都归零**, 通用分配器可以把它**回收** (通常在 VM 系统需要内存时).

**额外好处**: slab **保留对象的已初始化状态** — Bonwick 指出数据结构的**初始化与销毁很贵**, 把释放的对象**以初始化好的状态**留在链表里, 就避免了反复 init/destroy, 明显降低开销.

### 5.2 伙伴分配 (buddy allocation)

**动机**: 合并对分配器极重要, 所以有些方案**围绕"让合并变简单"**来设计. 最典型的是 **二进制伙伴分配器 (binary buddy allocator)** [K65].

**做法**:

1. 把空闲内存概念上看成**一块大小 $2^N$ 的空间**;
2. 请求到来时, **递归对半切**, 直到切出的块**刚够大** (再切一刀就太小);
3. 把这块返回用户;
4. **释放时**: 检查它的 **伙伴 (buddy)** 是否空闲; 是则合并成 2 倍大的块; 再检查上一层伙伴; **递归向上**, 直到伙伴在用或恢复整个空间.

**Figure 17.8: 64 KB 空堆里要 7 KB**

```
64 KB
├── 32 KB
│   ├── 16 KB
│   │   ├── 8 KB   <- 切给用户 (7 KB 请求)
│   │   └── 8 KB   <- 空闲 (伙伴)
│   └── 16 KB      <- 空闲
└── 32 KB          <- 空闲
```

- 递归切: $64 \to 32 \to 16 \to 8$; 8 KB 够放 7 KB, 而再切一刀只剩 4 KB 就不够了;
- **代价**: 只能给 **2 的幂**大小的块 ⇒ **内部碎片**. 本例浪费 $8-7 = 1\,\mathrm{KB}$.

**为什么伙伴算法合并这么快**: 一个块的伙伴地址**只差一位**, 哪一位由它在树里的**层数**决定:

$$
\text{buddy}(a) = a \;\oplus\; 2^{k},
$$

其中 $a$ 是块地址, $k$ 是该层块大小的以 2 为底的指数 (块大小 $=2^{k}$).

**例**: 64 KB 堆, 地址 0 处一个 8 KB 块 ($k=13$, 因 $8\,\mathrm{K}=2^{13}$):

- $\text{buddy}(0) = 0 \oplus 8192 = 8192$ — 即紧随其后的那个 8 KB 块;
- 若 8192 空闲 ⇒ 合成 16 KB (地址 0);
- 再上一层: $\text{buddy}(0) = 0 \oplus 16384 = 16384$, 若空闲 ⇒ 合成 32 KB;
- 再上一层: $\text{buddy}(0) = 0 \oplus 32768 = 32768$, 若空闲 ⇒ 恢复 64 KB.

> **手算口诀**: 兄弟块地址 $=$ 自己地址 **异或** 自己的大小; 合并后大小翻倍, 继续异或更大的幂. 因为一次异或只翻一位, "找伙伴"是 $O(1)$.

**命题 17.4 (buddy 的内部碎片上界)**
**假设**: 请求 $n$, 伙伴算法给出最小 $2$ 的幂 $2^{k}$ 满足 $2^{k}\ge n$ (且 $n>2^{k-1}$).
**结论**: 分配块 $< 2n$, 内部碎片 $2^{k}-n < n$; 相对浪费 $< 50\%$ 的请求量, 且随 $n$ 接近 $2^{k}$ 而趋近 0.
**证明**: 由 $2^{k-1} < n \le 2^{k}$ 得 $2^{k} < 2n$, 故 $2^{k}-n < n$. 例: $n=7\,\mathrm{K}$ ⇒ $2^{k}=8\,\mathrm{K}$, 碎片 $1\,\mathrm{K} < 7\,\mathrm{K}$. $\blacksquare$

### 5.3 其他想法 (p.15)

上述方案的**主要问题之一是扩展性 (scaling)**: 搜索链表可能很慢. 于是高级分配器改用**更复杂的数据结构**换性能: **平衡二叉树 (balanced binary tree)**, **伸展树 (splay tree)**, **偏序树 (partially-ordered tree)** [W+95]. 现代系统**多核 + 多线程**, 于是大量工作花在**多处理器友好**的分配器上: **Hoard** [B+00] (Berger 等) 与 **jemalloc** [E06] (FreeBSD / NetBSD / Firefox / Facebook 在用). 想看真实实现, 读 **glibc malloc** 的剖析 [S15].

---

## 6. §17.5 小结 (p.15–16)

本章讲的是**最基础的内存分配器**:

- 它们**无处不在**: 每个 C 程序都链接着一个; OS 内部也用它管理自己的数据结构;
- 像很多系统问题一样, **权衡很多**: 快 vs 省空间 vs 可扩展;
- **你对负载了解得越准, 就越能把它调好**;
- 造一个**又快, 又省空间, 又可扩展, 还对各种负载都好**的分配器, 至今仍是现代系统的**持续挑战**.

**三条结论 (背)**:

1. 变长分配 + 不可搬移 ⇒ **外部碎片**是结构性的; best / worst / first / next fit 只是**取舍**, 没有全能赢家; 链表**按地址排序**有利合并.
2. 彻底解法是**固定块大小** — 这就是**分页** (Ch.18): 物理帧等大, 空闲管理退化成"找空闲帧", 用**位图**或**空闲帧链表**即可.

---

## 7. 与 Lec11 slides 的对齐 (p.13–p.18)

| OSTEP Ch.17 | Lec11 slides | 讲义位置 |
|---|---|---|
| 分割 / 合并 | p.13 | §3.1, §4.6 |
| 块头与地址算术 | (slides 未展开) | §3.2, §3.8 |
| best fit | p.15 | §4.1, §4.5 |
| worst fit | p.16 | §4.2, §4.5 |
| first fit | p.17 | §4.3, §4.5 |
| next fit | p.18 | §4.4 |
| "无策略能消灭外部碎片" | p.18 结论 + p.30 | §4.6, 命题 17.3 |

> **课件与书的一处措辞差别**: slides 说 best fit "leaves small unusable holes", 书说 "small free chunk is now left over". 同一件事: **最小剩余块最容易变成以后没人要的小洞**.

---

## 8. 易错点与自测

### 8.1 易错点

1. **搜索大小写成 $N$**. 必须找 $N + \text{sizeof(header)}$; 请求 100 要切 108.
2. **`free(ptr)` 里写 `ptr - 1` 以为是减 1 字节**. `(header_t*)ptr - 1` 减的是 **`sizeof(header_t)`** 字节.
3. **以为 `free` 能拿到大小**. 它只有指针, 大小只能从 **header** 读.
4. **以为空闲链表的 `size` 含节点头**. 书里的 `size` 是**用户可用字节**, 节点头另算 ($4088 = 4096-8$).
5. **合并按链表相邻判断**. 必须按**地址相邻**判断; 链表不按地址排序时会漏合并 (这也是建议按地址排序的原因).
6. **以为 best fit 一定最好**. 它留下最小残块, 反而制造小洞; 本例 first fit 与 worst fit 结果相同.
7. **以为 first fit 与 next fit 结果总相同**. 只有从链表头开始时才可能同; next fit 从**上次位置**继续, 长期看分布不同.
8. **忘了 compact 在库层面不可行**. 指针已交给应用, 库无法安全搬移; OS 在分段里才能 compact.
9. **把 buddy 的浪费算成"没有碎片"**. 它消除**外部**碎片, 但引入**内部**碎片 (只能给 2 的幂).
10. **把 `sbrk` 当成"分配成功"**. 它只是**扩堆**; 扩完还要在堆里分配, 仍可能失败.

### 8.2 自测

1. 30 字节堆, 空闲 `[0,10)` 与 `[20,30)`. `malloc(1)` 用第二块, 返回地址与链表? (答: 返回 20; 链表 `addr:21 len:9` + `addr:0 len:10`)
2. 接上题, `free(10)` 后不合并, 请求 20 会怎样? 合并后呢? (答: 失败; 合并后 `addr:0 len:30` 成功)
3. header 8 字节, 请求 100, 实际切走多少? 4 KB 堆初始节点 `size` 多少? (答: 108; 4088)
4. 4 KB 堆连续 `malloc(100)` 三次, 用户指针各是多少? 剩余空闲多少? (答: 16392, 16500, 16608; 3764)
5. `free(16500)` 后链表头是谁, `next` 指向哪? (答: 16492, size 100; next = 16708)
6. 空闲链表 10, 30, 20, 请求 15: 四种策略各选哪块? 结果链表? (答: best 选 20 剩 5; worst/first/next 选 30 剩 15)
7. 64 KB 堆请求 7 KB, buddy 给多大? 浪费多少? 伙伴地址怎么算? (答: 8 KB; 1 KB; `addr XOR 8192`)
8. 为什么分配器不能靠紧凑消除碎片? (答: 指针已交给应用, 无法安全搬移)
9. 为什么 slab 要保留对象的初始化状态? (答: 初始化/销毁开销大, 保留就免去反复 init/destroy)
10. 分页为什么能回避外部碎片? (答: 块等大, 空闲管理退化为管理空闲帧)

---

## 9. 术语对照

| 中文 | English | 含义 |
|---|---|---|
| 空闲空间管理 | free-space management | 追踪并分配空闲内存 |
| 空闲链表 | free list | 记录空闲块的数据结构 (不必真是链表) |
| 外部碎片 | external fragmentation | 空闲块之间的小洞, 单块不够大 |
| 内部碎片 | internal fragmentation | 分出的块比请求大, 块内浪费 |
| 分割 | splitting | 把大空闲块切成"返回部分"+"剩余部分" |
| 合并 | coalescing | 把地址相邻的空闲块并成一块 |
| 块头 | header | 用户区之前的元数据, 至少含 size, 常有 magic |
| 魔数 | magic number | 完整性检查用的固定值 |
| 紧凑 | compaction | 搬移已分配块以消除碎片 (库层面不可行) |
| 最佳适配 | best fit | 选够大的最小块 |
| 最差适配 | worst fit | 选最大的块 |
| 首次适配 | first fit | 选第一个够大的块 |
| 下次适配 | next fit | 从上次位置继续的 first fit |
| 分离链表 | segregated list | 按大小分类的多条空闲链表 |
| slab 分配器 | slab allocator | 按对象大小做对象缓存的内核分配器 |
| 对象缓存 | object cache | slab 中某一大小的空闲对象链表 |
| 伙伴分配 | buddy allocation | 按 2 的幂切分, 伙伴地址差一位 |
