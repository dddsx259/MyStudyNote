# Guest01 内核错误处理 (error handling in operating systems) — 考场手册

- **来源**: `Lec/Guest01 error handling/Guest01 error handling.pdf` (53 页, guest lecture, 2026-11-27, Zixuan Fu)
- **定位**: guest/advanced topic; 不在 Q2–Q7 四主题主线内, 但 **范围写的是 all Lectures** → 可能以 **T/F 或短简答**出现
- **对应真题**: 无往年原题; 与 Lec04 (系统调用失败/返回值)、Lec14 (I/O 错误)、Guest02 (并发与共享状态) 接口
- **一句话**: **error 不是 bug**; 内核必须为「会失败的操作」写错误路径, 而错误路径要做三件事 — **check, clean up, report**.

---

## 0. 一页速览

### 0.1 概念链

外部条件不遂 (**error**) → 调用失败 → 操作已**半完成** → 错误路径: **检查 (check) → 清理 (cleanup) → 上报 (report)** → 三个作用域出错: **检查本身 / 函数内清理 / 函数外共享状态** → 共享状态四难题: **引用计数 / 框架所有权 / RCU 读者 / 超时** + **静默错误** → 检测: **静态分析 / 故障注入 fuzz / LLM**.

### 0.2 必背清单

1. **error ≠ bug**: error 是外部条件不遂 (磁盘满、页未映射、设备消失); bug 是程序**本应处理却没处理**.
2. **error 不能预防, 只能处理**; 每个可能失败的操作都要有失败分支.
3. 错误路径三职责: **check (判失败) / clean up (撤销已做的) / report (返回或记录)**.
4. 失败通常发生在操作**已经做了一半**时 → cleanup 必须**与已完成的步骤一一对应**.
5. **`goto` 清理链**: 每步失败跳到对应标签, 逐层弹出 («a stack, popped by hand»).
6. **三个作用域**: ①检查判错; ②函数内 cleanup 与步骤不匹配; ③函数外的**共享状态**已被别人使用.
7. 共享对象的所有权: 框架接管后**不能直接 free**; 用**引用计数 (reference counting)**, 最后一个用户释放.
8. **RCU**: 已发布的节点可能仍有读者在用 → 先 `list_del_rcu` + 宽限期, 再 `kfree_rcu`, 不能立即 free.
9. **超时 ≠ 取消**: timeout 只说明「你不再等了」, 设备/DMA 可能仍在写 → 必须先 **cancel** 再释放缓冲.
10. **不能把失败返回成 0** (a lie that travels); 后台错误没人可上报时也要**记录/上报**.

### 0.3 关键对照与口径

| 概念 | 判据 | 一句话 |
|---|---|---|
| error vs bug | 外部条件 vs 程序缺陷 | error 不可预防, 不处理才是 bug |
| cleanup vs rollback | 撤销本函数已做的 vs 恢复全局状态 | 错误路径做前者; 事务做后者 |
| timeout vs cancellation | 停止等待 vs 真正中止操作 | 超时后仍可能要 cancel 才能释放 |
| refcount vs ownership | 计数归零才释放 vs 单一所有者 | 共享对象用 refcount |
| 静默失败 vs 上报 | 返回 0/不记录 vs 传播错误 | 静默失败是 bug 温床 |
| 静态分析 vs fuzz vs LLM | 找候选 / 真跑 / 读代码+确认 | 三者互补 |

### 0.4 3 秒判断

| 看到 | 就答 |
|---|---|
| 「error 是程序写错了吗」 | 不是; bug 才是 |
| 「error 能预防吗」 | 不能; 只能处理 |
| 「cleanup 要做什么」 | 撤销**已执行**的步骤, 与步骤一一对应 |
| 「goto cleanup 是什么」 | 手工弹栈, 每层一个标签 |
| 「失败后能直接 free 共享对象吗」 | 不能; 可能还有别人在用 (refcount/RCU) |
| 「超时后能立刻释放缓冲吗」 | 不能; 先 cancel |
| 「失败返回 0 可以吗」 | 不可以; 谎言会传播 |
| 「静态分析能确认 bug 吗」 | 不能; 只给候选, 需运行/推理确认 |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 错误 | error | 外部条件不遂导致操作失败 | 不是程序缺陷 |
| 缺陷 | bug | 程序本身写错 | 「没写失败分支」是 bug |
| 错误路径 | error path | 失败时执行的清理与上报代码 | 常在极少情况下才跑 |
| 检查 | check | 判断调用是否失败 | 要检查**正确的条件** |
| 清理 | clean up | 撤销已经完成的步骤 | 必须与步骤一一对应 |
| 上报 | report | 返回错误码或记录日志 | 不能静默 |
| 清理链 | goto cleanup chain | 每步失败跳对应标签, 逐层弹出 | 手工维护的栈 |
| 作用域 | scope | 出错的层次: 检查 / 函数内 / 函数外 | 越往外越难 |
| 共享状态 | shared state | 已被其他上下文使用的对象 | 释放不再由你独占 |
| 引用计数 | reference counting | 计数归零才释放 | 最后一个用户负责 |
| 宽限期 | grace period | RCU 等待旧读者退出 | 之后才能 free |
| 超时 | timeout | 停止等待, 未必中止操作 | 需 cancel |
| 取消 | cancellation | 真正中止设备/DMA 操作 | 取消后才可释放 |
| 静默失败 | silent failure | 失败却返回成功/不记录 | 谎言会传播 |
| 故障注入 | fault injection | 人为让指定调用失败以跑错误路径 | 能覆盖罕见分支 |
| 静态分析 | static analysis | 从代码形状找可疑点 | 只给候选, 不能确认 |
| 模糊测试 | fuzzing | 跑真实内核找真实 bug | 受输入/调度限制 |

---

## 2. 机制详解

### 2.1 error vs bug

- **Crux**: 内核依赖大量操作成功, 但有些**必然**失败 (磁盘满、页未映射、设备消失).
- **定义**: **error** = 外部条件不遂, 不是程序写错; **bug** = 程序对该情况**没有处理**.
- **例子 (slides p.2)**: 规则文件让驱动读第 21 个值, 驱动只收集了 20 个, 却没检查就读取 → 内核越界读 → 850 万台机器崩溃. 其中「规则文件要求不存在的值」是 error; 「驱动不检查」是 bug.
- **代价**: error 不可预防, 只能处理; 不处理会把局部失败放大成系统崩溃.
- **边界**: 不是所有失败都能恢复; 不能恢复时应**有序终止/上报**, 而不是静默继续.

### 2.2 操作会「半完成」

- **Crux**: 失败往往发生在**已经做了一部分**之后.
- **机制**: 以简化 `write()` 为例 (ext4): 取锁 → 分配块 → 拷贝数据 → 提交/写设备 …; 每一步都可能失败.
- **关键**: 在**第 4 步**失败时, 前面的锁/块/数据已经就位 → 错误路径必须**按相反顺序**撤销.
- **失效模式**: cleanup 只撤销了一部分, 或撤销了没做的步骤 (双重释放/解锁未持有的锁).
- **边界**: 这是「函数内」问题; 若对象已发布给别的 CPU, 还叠加并发问题 (§2.4).

### 2.3 错误路径三职责: check, clean up, report

1. **Check**: 判断调用是否失败 (`if (ret)`); 要检查**正确的条件**, 不是「看起来相关」的条件.
2. **Clean up**: 按**相反顺序**撤销已完成的步骤 (解锁、释放块、丢弃半写数据).
3. **Report**: 返回错误码或记录日志; **不能**把失败伪装成成功.

**`goto` 清理链**:

```c
int f(void) {
    int ret = 0;
    lock(&l);
    ret = alloc(&buf);      if (ret) goto err_lock;
    ret = submit(buf);      if (ret) goto err_buf;
    ...
    unlock(&l);
    return 0;
err_buf:
    free(buf);              /* 撤销 alloc */
err_lock:
    unlock(&l);             /* 撤销 lock */
    return ret;
}
```

- **为什么用 `goto`**: C 没有 RAII/析构; 用标签把「弹栈」显式写出来, 每层失败只跳到自己该清理的位置.
- **边界**: 标签顺序必须与获取顺序**相反**; 漏一个标签就漏一层清理.

### 2.4 三个作用域

| 作用域 | 典型错误 | 正确做法 |
|---|---|---|
| **1. 检查本身** | 检查了错误的条件/漏检查 | 检查真实返回值与边界 |
| **2. 函数内清理** | cleanup 与已完成步骤不匹配 | 按相反顺序、逐层撤销 |
| **3. 函数外共享状态** | 对象已被别人使用却直接释放/静默失败 | refcount / 宽限期 / cancel / 上报 |

**作用域 3 的四个典型**:

1. **引用计数 (reference counting)**: 共享对象有多个用户 → 计数归零才 free; 失败路径只是「减一个用户」.
2. **框架所有权**: `device_register()` 成功后, 核心可能已在使用该对象 → 失败后**不能直接 free** (slides 引用内核注释: *Never directly free @dev after calling this function…*).
3. **RCU 读者**: `list_add_rcu` 发布后, 其他 CPU 可能仍在遍历 → 失败路径要 `list_del_rcu` + 等宽限期 + `kfree_rcu`, 不能立即 `kfree`.
4. **超时 ≠ 取消**: 驱动超时后 `kfree(buf)`, 但设备/DMA 可能仍在写该缓冲 → 必须先 `cancel` 再释放.

**静默失败 (shape B)**: 失败却 `return 0`, 或后台错误无人可上报. 后果是「谎言传播」: 上层以为成功, 后续状态全错.

### 2.5 为什么这些 bug 难找

- **罕见**: 错误处理代码在正常测试中几乎不执行; 越罕见的错误, 其 handler 越可能从没跑过.
- **攻击面**: 攻击者会**故意**制造错误来触发这些未测试路径.
- **三类工具的分工**:

| 方法 | 从哪里开始 | 能否确认真实 bug | 限制 |
|---|---|---|---|
| **静态分析** | 代码形状 | 不能, 只给候选 | 误报多, 无法确认可达性 |
| **故障注入 / fuzz** | 运行内核 | 能 (真跑) | 受输入与调度限制, 覆盖不全 |
| **LLM** | 读代码 | 可推理 + 可确认候选 | 依赖模型与提示 |

- **LLM 五步法 (slides p.44 概括)**: ①列出模块中所有错误处理代码; ②过滤: 是否触碰共享状态/是否静默; ③检查对象所有权 (谁负责释放); ④检查并发 (RCU/宽限期/超时); ⑤人工确认并给出修复.
- **边界**: 这是研究方法, 不是银弹; 考题若问「LLM 能否替代 fuzz」, 答「互补, 不能替代」.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| error vs bug | T/F, 简答 | 中 | 外部条件 vs 程序缺陷 |
| 错误路径三职责 | 简答 | 中 | check / clean up / report |
| cleanup 与步骤对应 | 简答/改代码 | 中 | 按相反顺序, goto 链 |
| 共享对象释放 (refcount/RCU/所有权) | T/F, 简答 | 中低 | 不能立即 free |
| timeout ≠ cancel | T/F | 中低 | 先 cancel 再释放 |
| 静默失败 | T/F | 中 | 失败返回 0 是 bug |
| 检测方法对比 | 简答 | 低 | 静态/fuzz/LLM 互补 |

### 3.2 辨析

1. **error vs bug**: error 是外部条件; bug 是没处理. 「磁盘满」是 error, 「没检查磁盘满」是 bug.
2. **cleanup vs rollback**: cleanup 撤销**本函数**已做的; rollback 恢复**全局/事务**状态. 内核错误路径多是前者.
3. **timeout vs cancellation**: 超时只是「我不等了」; 设备可能还在动. 必须先 cancel.
4. **refcount vs 单一所有权**: 共享对象用 refcount; 独占对象可直接释放.
5. **静态分析 vs fuzz vs LLM**: 找候选 / 真跑 / 读代码确认; 互补.
6. **静默 vs 上报**: 静默失败把局部错误变成系统错误.
7. **检查条件错 vs 漏清理**: 前者是「判错」, 后者是「撤销不全」; 都在函数内.
8. **函数内 vs 函数外**: 函数外多了「别人可能正在用」这一维.

### 3.3 常见错误

1. 认为 error 是程序写错 → 错, 那是 bug.
2. 认为 error 可以预防 → 错, 只能处理.
3. cleanup 只写「释放」忘了「解锁/撤销块」.
4. goto 标签顺序与获取顺序相同 (应相反).
5. 失败后直接 `free` 共享对象.
6. 超时后立即 `kfree` 缓冲.
7. 失败返回 0 (静默).
8. 认为静态分析能确认 bug.
9. 认为 fuzz 能覆盖所有错误路径.
10. 认为 LLM 可完全替代 fuzz.

---

## 4. 真题接口

### 4.1 映射

| 来源 | 关联点 | 本手册 |
|---|---|---|
| Lec04 | 系统调用返回值/失败分支 | §2.3 |
| Lec14 | I/O 失败、日志与一致性 | §2.3, §2.4 |
| Guest02 | 共享状态与并发 (RCU 读者) | §2.4 |
| 2026 范围 | all Lectures → T/F 可能问 error/bug | §3.1 |

### 4.2 3 分钟答题模板 (错误路径分析)

1. 这个操作**可能失败在哪几步**? 列步骤.
2. 失败时**已经做了什么**? 列「半完成」状态.
3. 错误路径要**撤销哪些**? 按相反顺序.
4. 对象**是否已共享**? refcount / 所有权 / RCU / 超时.
5. 失败**如何上报**? 返回码/日志, 不能静默.

### 4.3 英文答题句式

1. *An error is not a bug: the error is an external condition that did not go as assumed, while the bug is the missing handling code.*
2. *The error path must check the failure, undo the steps already performed in reverse order, and report the error.*
3. *A `goto` cleanup chain pops the partially built state one step at a time.*
4. *Once the object has been published to other CPUs, it cannot be freed immediately; the error path must wait for a grace period (RCU).*
5. *A timeout only means the driver stopped waiting; the device may still be writing, so the buffer must be cancelled before it is freed.*
6. *Returning 0 after a failure hides the error and lets it propagate to upper layers.*
7. *Static analysis only produces candidates, whereas fuzzing executes the kernel and therefore reports real bugs.*
