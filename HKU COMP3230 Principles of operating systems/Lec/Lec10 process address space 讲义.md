# Process Address Space and Address Translation: 进程地址空间与地址翻译

- **来源**: `Lec/Lec10 process address space.pdf` (26 页)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: ILO 2b (内存虚拟化原理与技术)
- **必读**: OSTEP Ch.13 Address Spaces; Ch.15 Address Translation
- **对齐阅读讲义**: `OSTEP 13 address spaces 讲义.md`; `OSTEP 15 address translation 讲义.md`

> 本讲从「进程如何看待内存」进入虚拟内存 (virtual memory, VM): 每个进程有自己的地址空间 (address space), OS + 硬件把虚拟地址 (virtual address) 翻译成物理地址 (physical address). 在三条简化假设下引入 **动态重定位 (dynamic relocation)** / **基址-界限寄存器 (base and bounds)**. 术语首次标英文. Final 相关: 非法访存是硬件 trap 再由 OS 处理; `fork` 后虚拟地址可相同.

---

## 0. 一页速览

| 主题 | 要点 |
|---|---|
| 地址空间 | Text / Data / Heap / Stack; 进程以为从 0 起, 最大如 32-bit 的 $2^{32}=4$ GiB |
| 多进程共享物理内存 | 不能把整块内存换到磁盘再换回 (太慢); 要多进程同时驻留 |
| 虚拟内存 | 程序里看到的都是 VA; OS+MMU 做 VA→PA; 须快且有保护 |
| 三假设 | 地址空间相对小; 必须连续放置; 各进程地址空间同大小 |
| Base & Bounds | PA = VA + base; 越界 → exception; 切换时保存/恢复这对寄存器 |
| 内部碎片 | 分区内堆栈之间空隙浪费 → 引出后讲分段 |

---

## 1. 进程地址空间 (p.5–6)

**地址空间 (address space)**: 进程对系统内存的私有视图. 典型布局:

- **代码段 (text / code)**: 指令
- **数据段 (data)**: 静态/全局数据
- **堆 (heap)**: 动态分配 (`malloc` 等), 通常向上长
- **栈 (stack)**: 局部变量, 调用帧, 通常向下长

程序员以为程序从地址 0 装入, 并拥有很大地址空间. 例: 32-bit 最大 $2^{32}=4$ GiB.

**容量记号 (p.6)**:

| 记号 | 含义 |
|---|---|
| KiB | $2^{10}=1024$ bytes |
| MiB | $2^{20}$ bytes |
| GiB | $2^{30}$ bytes |

---

## 2. 物理内存里放哪里? (p.7–10)

### 2.1 单用户单程序

最简单: 物理内存划一块给 **内核 (kernel)**, 剩余给唯一用户程序. 进程能否用「全部」物理内存? 不能 — OS 自己也要占一块分区.

### 2.2 时间共享整块内存 (太慢)

多程序时一种天真做法: 跑一会儿进程 A (几乎独占除 OS 外的内存) → 把 A 的状态与**全部内存内容**存盘 → 装入 B → 再跑. 开销极大, 性能极差.

### 2.3 多进程同时驻留 (Assumption 1)

**假设 1**: 进程地址空间相对较小, 即物理内存 ≫ 单个地址空间.

于是可把物理内存分成多个 **分区 (partition)**, 每分区给一进程. 引出核心问题 (**the cruxes**, p.10):

1. 哪个分区分给哪个进程?
2. 进程内某「虚拟地址」对应哪个物理地址? (进程 A 的 VA=100 与进程 B 的 VA=100 必须映射到不同物理位置)
3. 进程数 > 分区数怎么办?
4. 如何保证 A **不能**访问 B 的分区?

---

## 3. 虚拟内存与 MMU (p.11–13)

**虚拟内存 (virtual memory)**: OS 提供的透明内存虚拟化机制. 程序中看到的地址都是 **虚拟地址**; OS 与硬件协作翻译成 **物理地址**.

例: `printf("%p", &abc)` 打印的是虚拟地址 (如 `0x7ffeb3514ea4`), 不是「机器上真实从 0 起的物理布局」.

要求 (p.12):

1. **效率**: 每条指令/每次访存都可能翻译 → 必须极快
2. **保护**: 进程不能访问自己地址空间之外的位置

**内存管理单元 (Memory Management Unit, MMU)**: 处理器中专责快速 VA→PA 的硬件.

**OS 职责 (p.13)**:

- 为每个进程配置 MMU 翻译信息
- 跟踪物理内存使用 (空闲块 / 占用块)
- 拦截不当访存

---

## 4. 三条简化假设 (p.14)

| # | 假设 |
|---|---|
| 1 | 地址空间相对小 (物理内存大得多) |
| 2 | 地址空间必须在物理内存中 **连续** 放置 |
| 3 | 每个进程地址空间 **大小相同** |

本讲在这三条下讨论 **动态重定位**. 假设 2/3 在 Lec11 分段后会被放松.

---

## 5. 机制: 动态重定位 / Base and Bounds (p.15–18)

### 5.1 问题

OS 希望把进程放到物理内存任意合适位置, 不必从物理 0 起, 也不必每次执行固定同一物理位置. 对进程透明: 变量的物理位置可变.

### 5.2 硬件: base 与 bounds

MMU 需要两个寄存器:

- **基址寄存器 (base register)**: 该进程地址空间在物理内存中的起始 PA
- **界限 / 限长寄存器 (bounds / limit register)**: 地址空间大小 (或上界, 依实现约定)

例 (p.16): 进程 A 装在 32KB–48KB → `base = 32KB`, `bounds = 16KB`.

### 5.3 翻译公式

对进程产生的任意内存引用:

$$
\text{physical address} = \text{virtual address} + \text{base}
$$

**动态重定位 (dynamic relocation)**: 运行时物理位置可变 (如挂起后再装回另一块物理区). OS 只需在装入新位置时更新 base (及 bounds).

### 5.4 保护

翻译前硬件检查引用是否在界限内. 越界 → 处理器产生 **异常 / 中断 (exception / interrupt)**, 通知 OS 处理 (常见: 杀死进程). **非法访存路径是硬件 trap → OS**, 不是「静默忽略」(Final 选择题考点).

---

## 6. OS 侧: free list (p.19)

在假设 1–3 下, OS 把物理内存划成等大块, 用 **空闲链表 (free list)** 等结构标记空闲/占用. 创建进程时查表分配并更新; 进程终止时归还并更新.

---

## 7. 与 LDE 结合的运行时例子 (p.20–23)

与 Lec05 的 **有限直接执行 (limited direct execution)** 同构: boot 时初始化 trap table (含非法访存 handler), 启动 timer, 初始化进程表与 free list.

**启动进程 A (内核态)**:

1. 在进程表分配项
2. 分配内存, 设置 base/bounds
3. return-from-trap 进入 A (恢复寄存器, 用户态, 跳到 A 的 PC)

**A 运行**: 取指/访存时 MMU 做 VA→PA; 合法 load/store 才访问物理内存.

**定时器中断切到 B**:

1. 进入内核, 调度决定停 A 跑 B
2. `switch()`: 保存 A 的寄存器 (**含 base/bounds**) 到 A 的 PCB; 恢复 B 的 (含 B 的 base/bounds)
3. return-from-trap 进入 B

要点: **每 CPU 通常只有一对 base/bounds**, 故 context switch 必须切换这对寄存器.

**B 非法 load**: 越界 → trap → OS 决定杀死 B, 释放内存与进程表项.

---

## 8. 缺陷: 内部碎片 (p.24–25)

例: A 占 32KB–48KB, 但栈与堆之间大量「逻辑上未用」空间仍占满整块分区 → 别的进程用不了.

**碎片 (fragmentation)**: 系统无法利用某些「看起来空闲」的内存区域的现象.

**内部碎片 (internal fragmentation)**: 进程分到一个分区, 但未用满; 分区内部浪费, 又不能分给别人.

**The Crux (p.25)**: 如何有效支持「栈与堆之间可能有大片空闲」的地址空间? → 下一讲 **分段 (segmentation)**.

---

## 9. 小结 (p.26)

- 每 CPU 一对 base/bounds; 切换进程时 OS 必须保存/恢复
- 虚拟化内存: 硬件高效透明翻译; OS+硬件保证进程不能越界访存
- Base/bounds 简单, 但受连续分配与内部碎片限制

---

## 附录: Final 风格小例

**设定**: `base=32 KiB`, `bounds=16 KiB`. 进程发出 VA = 20 KiB.

- $20 < 16$? 否 → **越界** → trap → OS 处理 (通常终止)
- 若 VA = 4 KiB: PA = $4+32=36$ KiB, 合法

**证明思路 (保护充分性)**: 任意用户态访存先经 MMU 比较 VA 与 bounds; 越界不产生合法 PA 访问, 只产生 trap. 故在正确配置 base/bounds 且用户不能改这两寄存器的前提下, 进程无法读写他人分区.
