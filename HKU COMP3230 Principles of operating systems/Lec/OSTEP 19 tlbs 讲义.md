# OSTEP Ch.19 Paging: Faster Translations (TLBs): 阅读讲义

- **来源**: `Lec/OSTEP 19 tlbs.pdf` (16 页; `vm-tlbs.pdf`)
- **课程**: COMP3230B; 对应 `Lec/Lec12 improve paging.pdf` 前半
- **原书**: OSTEP Ch.19
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf

> 用 **TLB** 缓存 VPN→PFN, 避免每次访存都读页表. **Final**: TLB miss 后重做同一条指令. 术语首次标英文.

---

## 0. 一页速览

| 节 | 要点 |
|---|---|
| 动机 | 分页翻译太慢 (额外访存) |
| TLB | MMU 内相联缓存; hit 则快 |
| 局部性 | 数组遍历等展示空间局部性 |
| 谁处理 miss | hardware-managed vs software-managed (OS) |
| 上下文切换 | flush 或 ASID |
| 替换 | TLB 满时选牺牲项 |

---

## 1. Crux

分页正确但慢. **如何让地址翻译更快?**

答案: **Translation Lookaside Buffer (TLB)** — 翻译结果的硬件缓存.

---

## 2. TLB Control Flow (Hardware-managed)

书 Fig 19.1 算法大意:

```text
VPN = extract(VirtAddr)
if TLB hit on VPN:
    PFN = TLB[VPN]
    access memory at (PFN, offset)
else:
    // miss: walk page table (may fault if invalid)
    PFN = page_table[VPN]
    insert (VPN→PFN) into TLB  // 可能替换旧项
    retry access  // 常重执行当前指令
```

与 Lec12 p.6 流程图一致: hit → 一次数据访存; miss → 额外页表访问.

**Final 点**: TLB miss / page fault 时, 该指令通常 **尚未完成** → 处理完后 **重执行同一条**, 不是自动跳下一条.

---

## 3. Example: Array + Locality (Fig 19.2)

小地址空间上连续访问数组: 同一页内多次访问 → **一次 miss 后多次 hit** (空间局部性). 说明不大的 TLB 也能高命中率.

---

## 4. Who Handles the TLB Miss?

| 类型 | 行为 |
|---|---|
| **Hardware-managed** | 硬件查页表并填 TLB (x86 常见) |
| **Software-managed** | miss → trap 到 OS; OS 查表填 TLB 再返回 (如某些 MIPS) |

书 Fig 19.3: OS 处理 miss 的控制流. Fig 19.4: **MIPS TLB 项** 示例字段 (VPN, PFN, valid, ASID 等).

---

## 5. Context Switch

TLB 项属于某地址空间:

- **Flush**: 切换时清空 → 简单但冷启动 miss 多
- **ASID / PCI**: 项带地址空间 ID, 命中时匹配当前 ASID → 可保留跨进程项

Lec12 p.8 同.

---

## 6. TLB Replacement

容量小 (数十到数百项). 满则替换: LRU 近似等. 与物理页替换相关但对象是「翻译缓存项」.

---

## 7. 教材代码

本章以控制流伪代码与数组访问示意为主; **无完整独立 `.c` 程序正文**. 理解 Fig 19.1/19.3 算法即可对齐课件与 Final.

---

## 8. Summary

TLB 利用局部性把「两次内存访问」在常见路径降为「一次」. 与多级页表正交: hit 时多级也不添代价; miss 时多级更疼 (Ch.20).
