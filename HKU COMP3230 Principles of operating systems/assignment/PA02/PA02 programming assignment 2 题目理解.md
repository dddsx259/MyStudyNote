# Programming Assignment Two — 题目理解 (Jacobi heat)

- **来源**: `assignment/PA02/PA02 programming assignment 2.pdf`
- **Due**: **2026-11-13 10:59 AM**
- **分值**: 13 points (程序 12 + report 1; 缺文档 −1)
- **平台**: 最终须在 **workbench2** 用 `gcc` 可跑; 同步原语任选 **semaphores** 或 **mutex+CV**
- **材料**: `jacobi_seq.c` (顺序基线), `jacobi_template.c` (填空提示)
- **提交**: `jacobi_cond_{UID}.c` 或 `jacobi_sema_{UID}.c` + `report_{UID}.txt|docx|pdf` (可打包 zip/tgz)
- **完整解答/设计稿**: [`PA02 programming assignment 2 解答.md`](PA02%20programming%20assignment%202%20解答.md)
- **对齐**: Lec07–Lec08 / Tut3 / OSTEP Ch.26–28·30–31

---

## 目标一句话

把 Jacobi 迭代求二维稳态热分布从单线程改成 **多 worker + master 同步**: 每轮按行划分网格, worker 算完 barrier 等 master 交换 `u`/`w` 并判定收敛, 再继续或退出; 退出前用 `getrusage` 交统计给 master.

---

## 物理 / 数值背景 (够用即可)

- 边界: 三边 0, 一侧 (最后一行含角) 1000; 内部初值 25 (见 `initialize_array`)
- Jacobi: 用旧网格 `u` 算新网格 `w[i][j] = 0.25*(四邻)`; 再交换指针 / 角色
- 停: `max |w-u| ≤ EPSILON(0.001)` 或达到 `max_its`

---

## 功能与评分对齐

| 项 | 分 | 必须 |
|---|---|---|
| `jacobi_cond` / `jacobi_sema` | 12 | 编译运行; worker 数 = 参数; **并行**; 结果与 `jacobi_seq` 的 `.dat` 一致 (`diff`); 多线程/多尺寸; worker 感知终止; 统计回传 master; master `pthread_join` 后再打结果 |
| Report | 1 | ~500 词: 线程数 × 尺寸 × 同步开销 × elapsed; 写明测平台 (自机须写 CPU/核数) |
| Documentation | −1 若缺 | 文首姓名学号平台完成度; 行内注释 |

---

## 命令行

```text
./jacobi_seq [rows cols]                 # 默认 200 200
./jacobi_cond|sema [rows cols threads] # 默认 200 200 2
```

输出文件名约定: `{prog}_{M}_{N}_{thr}.dat` (顺序版无 thr 时按 seq 命名).

---

## 并行结构 (题面强制语义)

1. Master 在 `find_steady_state` 里创建 `thr_count` 个 worker.
2. 每轮: 各 worker 负责一段 **连续行** 的内部点更新, 并维护自己的局部 `diff` (或等价归约).
3. Worker 完成后 **等 master** (不能自行开下一轮).
4. Master 确认全员完成后: 交换 `u`/`w`, 看全局 `diff` / 迭代上限 → 广播 **继续** 或 **终止**.
5. 终止路径: worker `getrusage` → 把数据交给 master → 返回; master `join` 后打印每线程 user/system, 再打印 `find_steady_state` 自身 rusage; `main` 仍打与 seq 相同的汇总行.

**易错**:

- 全局 `diff` 必须是本轮所有 worker 的 **max**, 不能只看一个 worker
- 交换矩阵必须在 **所有** worker 写完 `w` 之后
- Mesa CV 用 `while` 谓词; 信号量则注意初始值与「还差几个 worker / 是否继续」计数
- 边界行不要被 worker 当内部点乱写

---

## Benchmark (report 用)

| 程序 | threads | sizes |
|---|---|---|
| `jacobi_seq` | — | 200² … 800² |
| 并行版 | 2–16 | 200² … 1000² |

在 workbench2 (或足够核的本机) 跑, 解释: 线程↑未必单调加速; 小网格同步占比高; 大网格计算占比高.

---

## GenAI

允许; 若用须另附 prompts/模型/是否采用片段的说明 (防抄袭核查).
