# OSTEP Ch.13 The Abstraction: Address Spaces: 阅读讲义

- **来源**: `Lec/OSTEP 13 address spaces.pdf` (9 页; 仓内 `vm-intro.pdf`)
- **课程**: COMP3230B; 对应课件 `Lec/Lec10 process address space.pdf`
- **原书**: OSTEP Ch.13, v1.10
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf

> 引入 **地址空间 (address space)** 抽象与 **内存虚拟化 (virtualizing memory)** 的目标. 与 Lec10 互补: 课件偏 base/bounds 机制; 本章偏「为何需要抽象」与 code/heap/stack 布局直觉. 术语首次标英文.

---

## 0. 一页速览

| 节 | 要点 |
|---|---|
| §13.1–13.2 | 早期: OS+单程序占物理内存; 多道/分时要多进程同驻, 保护变关键 |
| §13.3 | 地址空间 = 进程眼中的内存: code + heap + stack |
| Crux | 如何在一份物理内存上为多进程提供私有、可能很大的地址空间? |
| §13.4 | 目标: 透明 (transparency) / 效率 (efficiency) / 保护 (protection) |

---

## 1. Early Systems (§13.1)

早期机器几乎不提供内存抽象: 物理内存低端放 OS 例程, 剩余放 **当前唯一程序**. 用户期望低, OS 开发也简单.

---

## 2. Multiprogramming and Time Sharing (§13.2)

机器昂贵 → **多道程序 (multiprogramming)**: 多个进程就绪, I/O 时切换以提高 CPU 利用率.

进一步要交互 → **分时 (time sharing)**.

天真实现: 跑一会儿 → 把 **全部内存** 换到磁盘 → 装入另一进程. 寄存器级切换快, **整内存换出极慢**. 更好: **多进程同时留在物理内存** (书 Fig 13.2), 只切换谁跑. 于是 **保护 (protection)** 成为刚需: 不能读/写他人内存.

---

## 3. The Address Space (§13.3)

**地址空间**: 运行中程序对内存的视图, 含该程序全部内存状态. 典型三块:

| 区域 | 内容 | 生长 |
|---|---|---|
| **Code** | 指令 (常静态) | 基本不变 |
| **Heap** | `malloc`/`new` 动态数据 | 常向高地址 |
| **Stack** | 调用链, 局部变量, 参数/返回值 | 常向低地址 |

书 Fig 13.3 小例 (16KB): code 在低端, heap 向上长, stack 在高端向下长 — 约定而非唯一布局. 多线程共享地址空间后, 「一堆一栈」的漂亮对分不再简单成立.

重要: 描述的是 **抽象**; 进程并非真的占用物理 0..16KB, 而是装在任意物理位置 (Fig 13.2 中 A/B/C 不同起点).

### THE CRUX: How to Virtualize Memory

如何在单一物理内存上, 为多个进程构建 **私有、可能很大** 的地址空间抽象?

做到这一点即 **虚拟化内存**. 进程以为自己在某 VA (如 0) 且空间很大; 实际 load VA=0 必须落到该进程真正所在的 PA (如 320KB).

---

## 4. Goals (§13.4)

| 目标 | 含义 |
|---|---|
| **Transparency** | 程序几乎感觉不到虚拟化; 像有私有物理内存 |
| **Efficiency** | 时间与空间都要高效; 需硬件支持 |
| **Protection** | 进程互相隔离; OS 与应用隔离 |

另常提 **flexibility**: 程序可按习惯使用地址空间.

---

## 5. 教材代码: 打印 code / heap / stack 位置

本章正文给出的小程序 (Homework 工具链旁的示例思路; 书中打印三处地址):

```c
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char *argv[]) {
    printf("location of code : %p\n", main);           // 代码位置
    printf("location of heap : %p\n", malloc(100e6)); // 堆上大块
    int x = 0;
    printf("location of stack: %p\n", &x);            // 栈上局部变量
    return 0;
}
```

示例输出 (次序与绝对地址因 ASLR/平台而异):

```text
location of code : 0x1095afe50
location of heap : 0x1096008c0
location of stack: 0x7fff691aea64
```

| 输出 | 对应区域 | 与课件 |
|---|---|---|
| `main` 地址 | text/code | Lec10「从 0 起的幻觉」— 实际 VA 任意但布局分区清晰 |
| `malloc` 返回值 | heap | 动态数据 |
| `&x` | stack | 通常与 heap 分居地址空间两端 |

**本章无更长的独立 `.c` 仿真器**; Homework 建议用 `free` / 自写占内存程序 / `pmap` 观察真实进程映射.

---

## 6. Summary 与 Lec10 对齐

- 地址空间是 VM 的核心抽象 (code/heap/stack)
- 多进程同驻需要翻译 + 保护 → Lec10 的 MMU / base-bounds
- Homework 工具题可作实验, 非 Final 主型; Final 更考翻译与保护路径
