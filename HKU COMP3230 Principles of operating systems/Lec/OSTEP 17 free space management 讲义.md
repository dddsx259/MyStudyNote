# OSTEP Ch.17 Free-Space Management: 阅读讲义

- **来源**: `Lec/OSTEP 17 free space management.pdf` (18 页; `vm-freespace.pdf`)
- **课程**: COMP3230B; 对应 `Lec/Lec11` Required: **§17.1 & §17.3** (课件不含 §17.2; 下文对 §17.2 仅作策略所需的机制摘要)
- **原书**: OSTEP Ch.17
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf

> 管理 **变长空闲块**: 用户态 `malloc`/`free` 与 OS 分段分配同构. 对齐 Lec11 的 best/worst/first/next fit. 术语首次标英文.

---

## 0. 一页速览

| 节 | 覆盖 | 要点 |
|---|---|---|
| §17.1 | **必读** | 接口假设; 碎片; 无法任意 compact (指针已交出) |
| §17.2 | 略读 | 分割 / 合并 / header / 空闲链表嵌入 |
| §17.3 | **必读** | best / worst / first / next / 其他 |
| §17.4+ | 短 | buddy 等进阶可后读 |

---

## 1. Assumptions (§17.1) — 必读

**CRUX**: How to manage free space?

接口类似:

```c
void *malloc(size_t size);  // 返回至少 size 字节; 失败 NULL
void free(void *ptr);       // 释放先前 malloc 的块; 不接收 size 参数
```

关键约束:

- 一旦 `malloc` 把指针交给应用, 库 **一般不能搬移** 该块 (应用仍握旧指针) → **很难做 compaction**
- 故外部碎片是持久挑战

空闲区用 **free list** 等结构跟踪.

---

## 2. Low-level Mechanisms (§17.2) — 课件未要求, 摘要

策略依赖的底层机制 (读策略前只需建立直觉):

### 2.1 Splitting / Coalescing

- **分割 (splitting)**: 空闲块大于请求 → 切出请求大小, 剩余留在 free list
- **合并 (coalescing)**: `free` 时若邻块空闲 → 合成更大块 (Lec11 p.12)

### 2.2 Header 与 `free` 无 size 参数

因 `free(ptr)` 不传长度, 库在用户指针 **前方** 存 header (size 等):

```c
void free(void *ptr) {
    // 伪代码: header 紧挨在用户区之前
    header_t *h = (header_t *)ptr - 1;
    // 用 h->size 把块挂回 free list, 并尝试 coalesce
}
```

空闲块内部可嵌入 next/prev 指针, 避免额外元数据堆.

---

## 3. Basic Strategies (§17.3) — 必读

与 Lec11 同一组策略. 请求大小为 $n$, 在 free list 中找块:

| 策略 | 规则 | 优点 | 缺点 |
|---|---|---|---|
| **Best fit** | 选 $\ge n$ 的最小块 | 眼前浪费小 | 全表扫描; 易留无用碎片 |
| **Worst fit** | 选最大块 | 剩洞较大 | 全表扫描; 实践常不佳 |
| **First fit** | 从头第一个 $\ge n$ | 快 | 链表头部易碎 |
| **Next fit** | 从上次位置继续 | 分散 | 类似 first |

书中数值例与课件 freelist `[16][5][30][14]` 请求 13KB 同类: 展示分割后剩余如何回链.

**结论倾向** (书与课件一致): best fit 并不总优于 first/next; 小洞堆积可能更严重. **无策略能从根上消灭外部碎片** — 这是走向 **分页 (paging)** 的动机.

---

## 4. Other Approaches (§17.4) — 短

书提及 buddy allocation、slab 等; 非本讲 slides 重点. 分页世界里物理帧等大, 空闲管理简化为帧集合/位图 (见 Ch.18).

---

## 5. 教材代码

本章以 `malloc`/`free` 接口与 header 指针算术为主, **无完整可编译分配器 `.c` 正文**. Homework 用 `malloc.py` 类仿真比较策略 — 与 Lec11 策略表直接对应.

```c
// 接口级示例 (书 §17.1)
ptr = malloc(20);
free(ptr);   // 不传 20; 长度在块头
```

---

## 6. Summary

- 变长分配 + 不可随意 compact → 外部碎片
- §17.3 策略 = Lec11 best/worst/first/next
- 彻底回避问题 → 固定块大小 (分页)
