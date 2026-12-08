# Part03 线程与同步 题解思路

> 生成: final-review skill | 课程: COMP3230 | 单元: Part03 (Lec07–Lec08) | 源: `final-review/Part03 线程与同步 知识点.md`; `tut/Tut03 pthread 讲义.md`; `tut/Tut04 semaphore 讲义.md`; `assignment/PS02 problem set 2 解答.md` Q1–Q2; `final-review/PP02 2023-12-13 Final 中文解析.md` Q2/Q5; `final-review/PP01 2021-12-15 Final 中文解析.md` Q3; `题集/题集06 thread concept.md`; `题集/题集07 synchronization.md`
> 最后更新: 2026-12-07
> 覆盖: 技巧 A1–A6 (每个配一道完整例题) + 证明 P1–P2; 附录逐题登记 Tut03/Tut04/PS02/2023 Q2/Q5/2021 Q1(2)/Q1(7)/Q3/题集06/07; D/T 编号沿用 `Part03 知识点`

**编号约定**: `A{k}` = 一个可迁移技巧, 每条 = 识别信号 + 一道完整例题 (题目 + 中文翻译 + 完整解析, 代码题给完整 C 代码); 同型题只进 `变体`. `P{k}` = 证明 archetype. 知识点编号 `D{n}` / `T{n}` 与 [`Part03 线程与同步 知识点.md`](<Part03 线程与同步 知识点.md>) 一一对应.

## 0. 使用方法

- 先看 `A{k}` 的「识别信号」, 20 秒内决定套哪条; 再做完整例题; 最后扫「变体」确认认得出同型题.
- 代码题不要背行号, 背**四个判据**: 谓词怎么写、`while` 还是 `if`、`signal` 还是 `broadcast`、`k`/初值是不是线程私有.
- 判断题按 A5 的三行式写: **判真伪 → 点机制 → 给反例/正向机制**; 只写 T/F 无分.
- 证明题看 P1/P2: P1 是三要求逐条, P2 是不变式归纳; 两套骨架可套到锁与有界缓冲.
- 本 Part 的死锁只到「锁序/持有并等待」层面; 死锁四条件、银行家算法、哲学家资源图见 **Part04**.

## 1. 技巧与题型

### A1. CV 有界缓冲: 一次 1 个 → 一次 $k$ 个 (batch condition + broadcast)

- **识别信号**: 给出 CV 版生产者-消费者代码, 要求改成「每次放/取 $k$ 个」; 题面强调 **$k$ 对不同线程可以不同**; 或问「为什么这里 `signal` 不够」.
- **技巧要点**: 条件变量 (condition variable, CV) 的谓词从「有 1 个空位/数据」改成「**够不够一批**」—— 生产者 `count + k > N` 时等, 消费者 `count < k` 时等; 保留 `while`; 通知从 `signal` 换成 **`broadcast`**; `count` 一次性 `+= k` / `-= k`; $k$ 必须是**线程私有参数**.
- **做法**:
  1. 定共享状态: `buffer[N]`, `count`, `in`, `out`, `mv`, `notFULL`, `notEMPTY`; `k` 从 `arg` 取, 不设全局.
  2. 生产者: `lock` → `while (count + k > N) wait(notFULL)` → 连续放 $k$ 个 → `count += k` → `broadcast(notEMPTY)` → `unlock`.
  3. 消费者: `lock` → `while (count < k) wait(notEMPTY)` → 连续取 $k$ 个 → `count -= k` → `broadcast(notFULL)` → `unlock`.
  4. 检查 $k \le N$ (**必要条件**): 否则 `count + k > N` 恒真, 生产者永久等待. 但 $k\le N$ **不充分**: 若生产者一次 $k_p$、消费者一次 $k_c$, 且 $k_p+k_c>N$, 可能出现 $count=k_p$ 时生产者等空位、消费者又等 $k_c$ 个的互等 (例 $N=10,k_p=6,k_c=8$). 本题按考试默认「$k$ 可配对」作答; 严格化需 $k_p+k_c\le N$ 或允许部分批次.
  5. 复核: 检查与整批写入在同一临界区; 通知在改完 `count` 之后、`unlock` 之前.
- **完整例题** (`2023 Final Q5`, PP02 §5.1):

  **题目** (原卷英文, 以下为 PP02 译文; 代码保持原样):

  > 下面是一个生产者-消费者问题的实现, 其中假定每个生产者/消费者线程**每次只生产/消费一个数据项**.
  >
  > ```c
  > buffer[sizeofbuffer];
  > mutex_t mv;
  > cond_t notFULL, notEMPTY;
  > count = 0;
  >
  > Producer() {                      Consumer() {
  >   while (1) {                       while (1) {
  >     lock(mv);                         lock(mv);
  >     while (count == sizeofbuffer)     while (count == 0)
  >       cond_wait(notFULL, mv);           cond_wait(notEMPTY, mv);
  >     <<< put item into the buffer >>>  <<< get item into the buffer >>>
  >     cond_signal(notEMPTY);            cond_signal(notFULL);
  >     unlock(mv);                       unlock(mv);
  >   }                                 }
  > }                                 }
  > ```
  >
  > 请修改代码, 实现「一个生产者/消费者线程**每次生产/消费 $k$ 个**数据项」的版本. 注意 **$k$ 对不同线程可以不同**. 假定 $k \le$ `sizeofbuffer`.

  **中文翻译**: 即上 (原卷为英文; 关键约束是 $k$ 逐线程不同且 $k \le$ 容量).

  **解析**:

  1. **谓词**: 生产者要通过「一次放 $k$ 个」, 需要**至少 $k$ 个空位**, 即 `count + k <= N`; 等待条件写成 `while (count + k > N)`. 消费者需要**至少 $k$ 个数据**, 等待条件 `while (count < k)`. 不能写 `count == N - k`: `count` 可能从 $N-k+1$ 直接跳到更满, 用 `==` 会漏掉.
  2. **原子性**: `lock` 必须包住「检查谓词 + 放/取整批 + 更新 `count`」; 中途 `unlock` 会让别的线程看到「半个批次」, `count` 与实际内容不一致.
  3. **`while` 不能换 `if`**: `broadcast` 唤醒全部, 但只有一个能先拿到 `mv`; 其余醒来时 `count` 可能又被改坏; 这是 Mesa 语义 (Mesa semantics) 的直接后果 ([D15/T9]).
  4. **`broadcast` 不能留 `signal`**: $k$ 不同, 被唤醒者可能仍不满足 (它要 8 个而只剩 3 个), 它睡回去, 这次信号被**消费掉**; 本可推进的另一个线程没被唤醒 ⇒ 极端情况下全体睡死. `broadcast` 让每个等待者用自己的 $k$ 重查.
  5. **$k$ 的来源**: 从 `arg` 取 (`int k = *(int *)arg;`), 或作为线程局部量; 写成宏/全局常量与「各线程不同」矛盾.

  **完整 C 代码** (可直接改写). 题面的 `lock(mv)` / `cond_wait` / `cond_signal` 分别对应 Pthreads 的 `pthread_mutex_lock` / `pthread_cond_wait` / `pthread_cond_broadcast`:

  ```c
  #include <pthread.h>

  #define SIZEBUF 8                 /* 题面的 sizeofbuffer; 假设 k <= SIZEBUF */

  int buffer[SIZEBUF];
  int count = 0;                    /* 当前数据个数 */
  int in = 0;                       /* 生产者下一个写位置 */
  int out = 0;                      /* 消费者下一个读位置 */

  pthread_mutex_t mv = PTHREAD_MUTEX_INITIALIZER;
  pthread_cond_t  notFULL = PTHREAD_COND_INITIALIZER;
  pthread_cond_t  notEMPTY = PTHREAD_COND_INITIALIZER;

  int  produce_one(void);           /* 题面辅助函数 */
  void consume_one(int item);

  void *Producer(void *arg) {
      int k = *(int *)arg;          /* 本线程的批量, 1 <= k <= SIZEBUF */
      while (1) {
          int batch[SIZEBUF];       /* k <= SIZEBUF, 故够用 */
          for (int i = 0; i < k; i++)
              batch[i] = produce_one();

          pthread_mutex_lock(&mv);
          while (count + k > SIZEBUF)          /* 需要 k 个空位 */
              pthread_cond_wait(&notFULL, &mv);
          for (int i = 0; i < k; i++) {        /* 整批放入 */
              buffer[in] = batch[i];
              in = (in + 1) % SIZEBUF;
          }
          count += k;                          /* 一次更新 */
          pthread_cond_broadcast(&notEMPTY);   /* 可能满足多个消费者 */
          pthread_mutex_unlock(&mv);
          /* remaining work */
      }
  }

  void *Consumer(void *arg) {
      int k = *(int *)arg;
      while (1) {
          pthread_mutex_lock(&mv);
          while (count < k)                    /* 需要 k 个数据 */
              pthread_cond_wait(&notEMPTY, &mv);
          int batch[SIZEBUF];
          for (int i = 0; i < k; i++) {        /* 整批取出 */
              batch[i] = buffer[out];
              out = (out + 1) % SIZEBUF;
          }
          count -= k;
          pthread_cond_broadcast(&notFULL);    /* 可能满足多个生产者 */
          pthread_mutex_unlock(&mv);
          for (int i = 0; i < k; i++)
              consume_one(batch[i]);
          /* remaining work */
      }
  }
  ```

- **为什么用这个技巧**: 把「一次一个」的谓词 $count=N$ / $count=0$ 提升为「一批」的谓词, 是同一套 CV 模板的参数化; 难点不在语法, 而在**通知语义**随「多个等待者可能同时满足」从 `signal` 变为 `broadcast`, 以及 $k$ 的线程私有性.
- **变体**:
  - `2021 Final Q3(3)` coffee: 同一 CV 模板, 谓词 `coffee > 0`, 改变者 `BuyCoffee` 用 `broadcast` (见 §3.3 与 A5 变体).
  - `Tut03 Part III`: `done[0] && done[1]` 作为谓词, `while (!(done[0] && done[1])) wait`; 两个 worker 各 `signal` 一次.
  - `题集07 练4`: 只问「为何 `signal` 不够」, 用 $k$ 不同 + 信号被消费作答.
  - `2021 Final Q3(3)` 的 `WaitThenDrink` 还要「持锁喝」实现「至多一人在房间」, 与缓冲的互斥锁同一用途.
- **易错**:
  1. 只改一边谓词 (生产者改了消费者没改), 或把 `>` 写成 `==`.
  2. `signal` 不换 `broadcast` (2023 Q5 的核心扣分点).
  3. 把 $k$ 设成全局/宏, 与「$k$ 因线程而异」矛盾.
  4. 解锁后再放/取整批, 破坏批次原子性.
  5. 只写 `k <= N` 就宣称无死锁; $k>N$ 必死, 但 $k_p+k_c>N$ 也可能互等 — 要写清假设.
- **关联**: §1 D18 (有界缓冲), D15 (CV), D4 (参数); §2 T9 (Mesa → `while`), T10 (不记历史), T12 (CV 缓冲安全性).

### A2. 信号量 (semaphore): 顺序同步与有界缓冲的初值/次序

- **识别信号**: 题面出现「A 必须等 B 完成」「先发生的事件不能丢」「用信号量而不用 CV」; 或问三个信号量的**初值**、`wait` 的**次序**、谁 `post`.
- **技巧要点**: **初值 = 初始化后愿意立刻发放的许可数**: 互斥 1, 顺序 0, 计数资源 $R$, 有界缓冲 `empty=N, full=0, mutex=1`. **完成方 `post`, 等待方 `wait`**; `sem_wait` **不释放任何锁**, 所以必须**先等资源信号量, 再拿 `mutex`**.
- **做法**:
  1. 判断用途: 互斥 (1) / 顺序 (0) / 计数 ($R$).
  2. 顺序同步: 完成方在**完成动作之后** `post`; 等待方在**使用结果之前** `wait`, 需要等 $m$ 个事件就 `wait` $m$ 次.
  3. 有界缓冲: `empty=N` (空位), `full=0` (数据), `mutex=1` (保护 `buffer/in/out`); 生产者 `wait(empty) → wait(mutex) → put → post(mutex) → post(full)`, 消费者对称; 不变式 `empty + full = N` (稳定时刻, 证明见 P2).
  4. 检查次序: 资源 `wait` 在外, `mutex` 在内; 反了会「持锁等资源」→ 死锁.
  5. 检查 `post` 方向: 生产资源者 `post` 对方等待的信号量 (生产者 `post(full)`, 消费者 `post(empty)`).
- **完整例题** (`Tut04 Part II` 口径 + 自拟扩展):

  **题目** (自拟, 按 Tut04 Part II / Lec08 §7 的 API 与口径):

  > 三个 worker 线程与一个 main 线程. 每个 worker 执行 `compute(i)`, main 必须等**三个都完成**后才执行 `report()`. 现有两种候选:
  > (i) 一个初值 0 的信号量 `done`;
  > (ii) 一个 CV `c` + `int finished = 0` + mutex `m`.
  > (a) 给出 (i) 的完整代码与初值.
  > (b) 若某 worker 在 main `wait` **之前**就 `post`, main 会阻塞吗? 为什么?
  > (c) 若把 (i) 换成「没有状态变量的 CV」, worker 先 `signal` 会怎样?
  > (d) 若用三个信号量实现容量 $N=4$ 的有界缓冲, 给出三个初值与 `wait` 次序, 并说明为何 `wait(mutex)` 不能放最前.

  **中文翻译**: 本题为中文自拟, 题面即中文; 术语对应 `sem_wait` = P = down, `sem_post` = V = up.

  **解析**:

  **(a)** `done` 初值 **0**: 一开始没有任何「已完成」许可. 每个 worker 完成计算后 `post` 一次; main `wait` 三次.

  ```c
  #include <semaphore.h>
  #include <pthread.h>

  void compute(int i);              /* 题面辅助函数 */

  sem_t done;                        /* 初值 0: 尚无完成事件 */

  void *worker(void *arg) {
      int i = *(int *)arg;
      compute(i);                    /* 完成本线程的工作 */
      sem_post(&done);               /* 报告: 我完成了 */
      return NULL;
  }

  int main(void) {
      pthread_t t[3];
      int id[3] = {0, 1, 2};
      sem_init(&done, 0, 0);         /* 第二参 0 = 线程间共享 */

      for (int i = 0; i < 3; i++)
          pthread_create(&t[i], NULL, worker, &id[i]);

      for (int i = 0; i < 3; i++)
          sem_wait(&done);           /* 收齐 3 个完成许可 */

      report();                      /* 三个 compute 都已完成 */
      for (int i = 0; i < 3; i++)
          pthread_join(t[i], NULL);
      sem_destroy(&done);
      return 0;
  }
  ```

  **(b)** 不阻塞. 信号量**记计数**: worker 先 `post` 使 `done` 从 0 变 1; main 后来 `wait` 时值 $>0$, 减 1 后立即返回. 即使三个 worker 都在 main `wait` 之前 `post`, `done` 会累到 3, main 的三次 `wait` 连续通过. 这就是「先 post 后 wait」不丢许可 ([T10]).

  **(c)** 无状态变量的 CV 会丢唤醒: worker 先 `signal` 时队列为空, 信号直接消失; main 后来 `wait` 时无条件睡眠, 永远没人再 `signal` ⇒ 永久阻塞. 修复: 加 `finished` 状态变量, worker 持锁 `finished++; signal/broadcast;`, main `while (finished < 3) wait;` ([D15]).

  **(d)** 初值: `empty = N = 4`, `full = 0`, `mutex = 1`. 完整代码:

  ```c
  #include <semaphore.h>
  #include <pthread.h>

  #define N 4
  int buffer[N];
  int in = 0, out = 0;
  sem_t empty, full, mutex;

  int  produce(void);               /* 题面辅助函数 */
  void consume(int item);

  void init(void) {
      sem_init(&empty, 0, N);       /* N 个空位 */
      sem_init(&full,  0, 0);       /* 0 个数据 */
      sem_init(&mutex, 0, 1);       /* 二值锁 */
  }

  void *producer(void *arg) {
      while (1) {
          int item = produce();
          sem_wait(&empty);         /* 先等资源 (可能阻塞, 不持锁) */
          sem_wait(&mutex);         /* 再进临界区 */
          buffer[in] = item;
          in = (in + 1) % N;
          sem_post(&mutex);         /* 出临界区 */
          sem_post(&full);          /* 已填数 +1 */
          /* remaining work */
      }
  }

  void *consumer(void *arg) {
      while (1) {
          sem_wait(&full);          /* 先等数据 */
          sem_wait(&mutex);
          int item = buffer[out];
          out = (out + 1) % N;
          sem_post(&mutex);
          sem_post(&empty);         /* 空位 +1 */
          consume(item);
          /* remaining work */
      }
  }
  ```

  `wait(mutex)` **不能放最前**: 缓冲满时 `empty=0`, 生产者若先拿到 `mutex` 再 `wait(empty)`, 它会**持锁睡眠**; 消费者要取数据必须先 `wait(mutex)`, 但锁被生产者持有 ⇒ 消费者睡, 生产者等消费者 `post(empty)` ⇒ 循环等待, 死锁 ([T17]). 规则: **never block while holding the mutex**; 资源信号量必须在 `mutex` 外面等.

- **为什么用这个技巧**: 信号量把「已经发生了几次」编码进整数, 所以顺序同步不需要额外的状态变量, 也不会出现 CV 的丢唤醒; 代价是**没有 owner**, 且 `wait` 不释放锁, 次序错就死锁.
- **变体**:
  - `Tut04 Part II`: parent 等 child 的 `post`; 对照「无状态变量 CV 会丢信号」.
  - `Tut04 Part III` PA2 Jacobi: master 等全部 worker 完成, 用计数信号量或 `mutex+CV` 二选一.
  - `题集07 P6`: 二值信号量当锁, 初值 1; `题集07 练3`: Thread1 等 Thread2/T3, 初值 0, T1 `wait` 两次.
  - `题集07 练1`: 交换 `sem_wait` 顺序 → 满/空时死锁, 与 (d) 同型.
- **易错**:
  1. 顺序同步初值写 1 (变成互斥锁, 等待方直接通过).
  2. 互斥初值写 0 (第一个 `wait` 就睡, 没人能进).
  3. `sem_post` 以为会阻塞 —— **永不阻塞**.
  4. `empty` 写死为 1; 只有 $N=1$ 才对 (2021 Q1(7) 的错项).
  5. 先 `wait(mutex)` 再 `wait(empty/full)`; 持锁等资源.
- **关联**: §1 D16 (信号量), D17 (顺序同步), D18 (有界缓冲); §2 T10 (记计数), T13 (`empty+full=N`), T17 (次序死锁).

### A3. 读者-写者 (readers-writers): 读者优先的写者饥饿与写者优先 turnstile

- **识别信号**: 题面出现「读者可并发」「写者必须独占」「谁会饿死」「是否公平」「改成写者优先」; 或给 `readcount + semMutex + readMutex` 的代码问问题.
- **技巧要点**: **第一个读者** `wait(semMutex)` 替全体读者挡住写者, **最后一个读者** `post(semMutex)` 放行; `readcount` 只在 `readMutex` 下修改. 课堂版是**读者优先**: 新读者看到 `readcount>0` 就直接进, **不检查写者**, 所以写者可能饥饿. 改**写者优先**: 加闸门 (turnstile) 二值信号量, 写者到达先 `wait(turnstile)` 关闸门, 新读者被挡在门外.
- **做法**:
  1. 写 `StartRead/EndRead`: `wait(readMutex); readcount++; if (readcount==1) wait(semMutex); post(readMutex);` / `wait(readMutex); readcount--; if (readcount==0) post(semMutex); post(readMutex);`.
  2. 写 `StartWrite/EndWrite`: `wait(semMutex)` / `post(semMutex)`.
  3. 判公平: 新读者是否检查「有写者在等」; 不检查 ⇒ 读者优先.
  4. 改写者优先: 加 `turnstile` 初值 1; `StartRead` 先 `wait(turnstile)` 再进读者簿记, 簿记完 `post(turnstile)`; `StartWrite` 先 `wait(turnstile)`, 再 `wait(semMutex)`, `EndWrite` 依次 `post(semMutex)`、`post(turnstile)`.
  5. 复核: 写者之间也互斥 (`semMutex` 只允许一个); 读者之间可并发 (`do_reading` 不持 `semMutex`).
- **完整例题** (`PS02 Q2` + `Lec08 §8`):

  **题目** (按 PS02 Q2 题面与 Lec08 §8 原码):

  > 课堂的读者-写者解如下 (二值信号量, `readcount` 当前读者数):
  >
  > ```c
  > sem_t semMutex;    /* 保护共享数据 */
  > sem_t readMutex;   /* 保护 readcount */
  > int readcount = 0;
  >
  > void StartRead(void) {
  >     sem_wait(&readMutex); readcount++;
  >     if (readcount == 1) sem_wait(&semMutex);
  >     sem_post(&readMutex);
  > }
  > void EndRead(void) {
  >     sem_wait(&readMutex); readcount--;
  >     if (readcount == 0) sem_post(&semMutex);
  >     sem_post(&readMutex);
  > }
  > void StartWrite(void) { sem_wait(&semMutex); }
  > void EndWrite(void)   { sem_post(&semMutex); }
  > ```
  >
  > (a) 说明该解为何是**读者优先**, 并构造一个写者**永远**进不去的到达序列.
  > (b) 用 `turnstile` 二值信号量把它改成**写者优先**, 给出完整代码.
  > (c) 评论两种策略的公平性; 它们是否 FIFO?

  **中文翻译**: 即上 (PS02 Q2 原题问 fairness 与 starvation; 这里把 (b) 具体化为 turnstile 改写).

  **解析**:

  **(a)** 写者 W 到达时已有读者 R1 在内 (`readcount=1`, `semMutex=0`), W 阻塞在 `semMutex`. 只要在 R1 离开前总有新读者到达, 新读者 `StartRead` 看到 `readcount>0`, **不检查 W 是否在等**, 直接 `readcount++` 进入读区. 于是 `readcount` 永不回 0, `EndRead` 永不 `post(semMutex)`, W 永远等. 这是**写者饥饿 (writer starvation)**, 不是死锁: 系统在推进, 只是 W 永远轮不到 ([T15]).

  **(b)** 加 `turnstile` (初值 1) 作为「闸门」:

  ```c
  #include <semaphore.h>

  sem_t semMutex;     /* 共享数据锁: 第一个读者/写者持有 */
  sem_t readMutex;    /* 保护 readcount */
  sem_t turnstile;    /* 闸门: 写者到达时关闸, 挡住新读者 */
  int readcount = 0;

  void init(void) {
      sem_init(&semMutex, 0, 1);
      sem_init(&readMutex, 0, 1);
      sem_init(&turnstile, 0, 1);
  }

  void StartRead(void) {
      sem_wait(&turnstile);              /* 有写者在等则在这里排队 */
      sem_wait(&readMutex);
      readcount++;
      if (readcount == 1)
          sem_wait(&semMutex);           /* 第一个读者挡住写者 */
      sem_post(&readMutex);
      sem_post(&turnstile);              /* 读者已进场, 放行后续一个 */
  }

  void EndRead(void) {
      sem_wait(&readMutex);
      readcount--;
      if (readcount == 0)
          sem_post(&semMutex);           /* 最后一个读者放行写者 */
      sem_post(&readMutex);
  }

  void StartWrite(void) {
      sem_wait(&turnstile);              /* 关闸: 后续读者被挡 */
      sem_wait(&semMutex);               /* 等现有读者全部离开 */
  }

  void EndWrite(void) {
      sem_post(&semMutex);
      sem_post(&turnstile);              /* 开闸: 放行下一批 */
  }
  ```

  **为什么消除写者饥饿**: 写者一旦到达并拿到 `turnstile`, 新读者就卡在 `StartRead` 的第一行; 现有读者读完 (`readcount` 回 0) 后 `post(semMutex)`, 写者进入. 写者不再需要和源源不断的新读者竞争 `semMutex`.

  **(c)** 两种策略都**不是 FIFO**: 课堂版读者优先, 写者可能饿死; turnstile 版写者优先, 读者可能饿死 (写者连续到达时 `turnstile` 一直被写者占用). `sem_post` 唤醒哪一个等待者也不保证顺序. 另外, turnstile 版严格来说只在信号量唤醒**公平**时保证写者优先; POSIX 不保证 FIFO, 若读者持续抢到 `turnstile`, 写者仍可能被插队; 严格的写者优先用 PS02 Q2(b) 的 `waiting_writers` 计数 + CV (新读者看到有写者在等就 `wait`). 公平性与吞吐是取舍: 读者优先吞吐高, 写者优先保证写者能进; 要严格 FIFO 需要额外的排队机制 (讲义未展开).

- **为什么用这个技巧**: 读者-写者的核心是**计数 + 首末转换**: 用 `readcount` 把「多个读者」折叠成「一个写者需要等的整体」, 首读者替全体挡写者, 末读者替全体放行. 公平性则由「新读者是否检查写者」这一句话决定.
- **变体**:
  - `PS02 Q2(b)`: 学生用 `waiting_writers/writerIn/numReader + OkRead/OkWrite` 的 CV 版; 与 turnstile 同思想 (写者到达先登记, 新读者看 `waiting_writers>0` 就等), 但用 CV 需要 `while` 重查.
  - `题集07 练2`: 只问「写者何时饥饿」, 用 `readcount` 永不回 0 作答.
  - `OSTEP Ch.31 §31.5` 的 `rwlock_t` 版本: `lock + writelock + readers`, 与课堂版同构.
- **易错**:
  1. 把 `readcount++` 放在 `readMutex` 外 (计数竞态).
  2. 说「写者之间可以并发」——写者必须独占.
  3. 说课堂版「公平」或「写者优先」——它是读者优先, 写者饥饿.
  4. 改 turnstile 时只在 `StartWrite` 加 `wait(turnstile)` 而 `StartRead` 不加, 挡不住新读者.
  5. `EndWrite` 忘记 `post(turnstile)`, 后续读者永久阻塞.
- **关联**: §1 D19 (读者-写者); §2 T14 (三要求), T15 (写者饥饿).

### A4. 锁顺序与 transfer 死锁修复

- **识别信号**: 两个线程各锁两个对象, 顺序相反; 题面问「何种同步失败」「给出触发序列」「改写且保持线程安全」; 典型是银行转账 `transfer(from,to)`.
- **技巧要点**: 互斥锁 (mutex) 的**循环等待**导致死锁, 修法有三: ①**全序加锁** (按账户 `id` 从小到大, 两把锁顺序一致), ②`trylock` 失败就释放第一把重试 (破坏持有并等待, 可能活锁), ③一把全局锁 (正确但串行). 考试首选 ①, 因为无活锁、并发度也够.
- **做法**:
  1. 找出每个线程的加锁序列; 若存在 $A \to B$ 与 $B \to A$, 就是环.
  2. 给所有锁对象一个**全序** (id/地址/编号); 每条线程按同一方向加锁.
  3. 解锁用**反序** (`second` 先, `first` 后).
  4. 余额更新仍在两把锁内, 保证线程安全; 不要为了「避免死锁」把锁提前放掉.
  5. 检查边界: `from == to` 时不能对同一把非递归 mutex 加两次.
- **完整例题** (`PS02 Q1`):

  **题目** (按 PS02 Q1 题面; 代码为描述性骨架):

  > 每个 `Account` 自带一把 `pthread_mutex_t lock`. 题面给出的转账实现先锁 `from` 再锁 `to`:
  >
  > ```c
  > typedef struct { int id; int balance; pthread_mutex_t lock; } Account;
  >
  > void transfer(Account *from, Account *to, int amount) {
  >     pthread_mutex_lock(&from->lock);
  >     pthread_mutex_lock(&to->lock);
  >     if (from->balance >= amount) {
  >         from->balance -= amount;
  >         to->balance += amount;
  >     }
  >     pthread_mutex_unlock(&to->lock);
  >     pthread_mutex_unlock(&from->lock);
  > }
  > ```
  >
  > Thread 1 执行 `transfer(A, B, 100)`, Thread 2 执行 `transfer(B, A, 50)`, 两者并发.
  > (a) 这是何种同步失败?
  > (b) 给出一个触发该失败的完整交错 (含线程切换).
  > (c) 改写 `transfer`, 彻底避免该问题且保持线程安全.

  **中文翻译**: 即上 (原卷为英文; 关键信息是「先 from 后 to」与两个反向转账).

  **解析**:

  **(a)** **死锁 (deadlock)**, 不是数据竞争: 余额更新本身在两把锁内是互斥的; 问题是两把锁的获取顺序相反, 形成**循环等待 (circular wait)**.

  **(b)** 触发交错:

  1. T1 `lock(A)` 成功, 持有 A.
  2. 发生线程切换 (T1 尚未锁 B).
  3. T2 `lock(B)` 成功, 持有 B.
  4. T2 `lock(A)` 阻塞 (A 被 T1 持有).
  5. T1 恢复, `lock(B)` 阻塞 (B 被 T2 持有).
  6. T1 持 A 等 B; T2 持 B 等 A; 双方永久阻塞.

  **(c)** 全序加锁: 按 `id` 小者先锁. 假设 `id` 唯一且 `from != to`.

  ```c
  #include <pthread.h>

  void transfer(Account *from, Account *to, int amount) {
      if (from == to) {                       /* 同一账户: 只锁一次 */
          pthread_mutex_lock(&from->lock);
          /* 自转账: 余额不变, 直接返回 */
          pthread_mutex_unlock(&from->lock);
          return;
      }

      Account *first  = (from->id < to->id) ? from : to;
      Account *second = (from->id < to->id) ? to   : from;

      pthread_mutex_lock(&first->lock);
      pthread_mutex_lock(&second->lock);

      if (from->balance >= amount) {
          from->balance -= amount;
          to->balance += amount;
      }

      pthread_mutex_unlock(&second->lock);    /* 反序解锁 */
      pthread_mutex_unlock(&first->lock);
  }
  ```

  **为什么正确**: 每条线程都按 `id` 递增顺序加锁, 所以「持有一把大 id 的锁再去等小 id 的锁」不可能发生; wait-for 图无环 ⇒ 无循环等待. 两把锁仍覆盖余额更新, 故线程安全.

  **备选 (trylock)**: 拿不到第二把就放开第一把重试, 破坏「持有并等待」; 可能活锁, 不如全序.

  ```c
  void transfer_try(Account *from, Account *to, int amount) {
      if (from == to) return;
      for (;;) {
          pthread_mutex_lock(&from->lock);
          if (pthread_mutex_trylock(&to->lock) == 0)
              break;                          /* 两把都拿到 */
          pthread_mutex_unlock(&from->lock);  /* 放手, 重试 */
      }
      if (from->balance >= amount) {
          from->balance -= amount;
          to->balance += amount;
      }
      pthread_mutex_unlock(&to->lock);
      pthread_mutex_unlock(&from->lock);
  }
  ```

- **为什么用这个技巧**: 死锁不是「锁坏了」, 而是「获取顺序成环」; 全序加锁把环变成偏序, 是**零运行时开销**的修法. `trylock` 是「回退」思路, 适合不能预知顺序的场合, 但引入活锁.
- **变体**:
  - `PS02 Q1(c)` 的另外两个可接受答案: `trylock` 回退、一把全局 `transfer_lock`.
  - `2021 Q3(2)` coffee mutex: `lock; if (coffee == 0) Buy(); unlock;` — 检查与购买在同一临界区, 是 A4 的最小互斥用法.
  - `2021 Q3(1)` coffee 便条: 用 `noteA/noteB` 做**不对称退让**的纯软件互斥, 不是锁序; 只作互斥协议变体登记 (见 PP01 §3.4).
  - `题集07 P3` (单核自旋死锁) 与 `哲学家全拿左叉`: 同属循环等待, 但那是资源获取协议, 见 **Part04**.
  - `PS02 Q3` 银行家算法: 死锁避免, `cross-ref Part04`.
- **易错**:
  1. 只统一**加锁**顺序, 解锁却按原顺序 (解锁顺序不影响死锁, 但对称写法更安全).
  2. 全序后仍在中途 `unlock` 再锁 (破坏原子性).
  3. `from == to` 时对同一把非递归 mutex 加两次 → 自死锁.
  4. `trylock` 版本忘记释放第一把就 `continue` (泄漏锁).
  5. 把死锁答成「数据竞争」或「race condition」; 余额更新本身是互斥的.
- **关联**: §1 D22 (锁粒度), D9 (锁抽象); §2 T17 (持锁等资源); 死锁四条件/预防/避免见 **Part04**.

### A5. 并发 T/F 判断: 五条陈述的三行式作答

- **识别信号**: 「TRUE or FALSE, 必须说明理由」; 5 小题各 2 分; 陈述围绕「单核/多核」「写者独占」「sem owner」「CV 历史」「sem 计数」.
- **技巧要点**: 每题写三行: **①判真伪** (只写 True/False) → **②点机制** (mutex ownership / Mesa / no history / counting / writer exclusiveness / per-core interrupt mask) → **③给反例或正向机制**. 总判据只有一条: **这个原语记不记历史, 有没有 owner**.
- **做法**:
  1. 先圈出陈述里的**绝对词**: "must", "iff", "always", "before" —— 这些最容易是 False.
  2. 对 CV 题: 问「无人等待时 signal 会怎样」→ 丢失.
  3. 对 sem 题: 问「无人等待时 post 会怎样」→ 计数 +1, 保存.
  4. 对 mutex 题: 问「谁能 unlock」→ 只有 owner.
  5. 对单核/多核题: 问「这个机制解决的是抢占还是并行」.
- **完整例题** (`2023 Final Q2`, PP02 §2.1):

  **题目** (原卷英文, 以下为 PP02 译文):

  > 下列说法是 TRUE 还是 FALSE? 必须**说明理由**. (每题 2 分, 没有解释不给分.)
  >
  > **(a)** 一个在多核系统上正确的并发问题解法, 也应该适用于单核系统; 但反过来不一定成立.
  >
  > **(b)** 在读者-写者问题中, 线程 X 与 Y 可以同时访问共享资源, **当且仅当** X 与 Y 都在读, 或者 X 与 Y 都在写.
  >
  > **(c)** 若某线程对一个二元信号量执行了 `sem_wait()`, 它**必须**最终对同一信号量执行 `sem_post()`; 不这样做会导致同步错误.
  >
  > **(d)** 若线程 X 在线程 Y 调用 `cond_wait()` **之前**调用 `cond_signal()`, 这能让 Y 从 `cond_wait()` 返回而不阻塞.
  >
  > **(e)** 若线程 X 在线程 Y 调用 `sem_wait()` **之前**调用 `sem_post()`, 这能让 Y 从 `sem_wait()` 返回而不阻塞.

  **中文翻译**: 即上.

  **解析**:

  **(a) TRUE.** 多核正确 ⇒ 排除了**所有**交错, 包括真正并行的执行; 单核的一次运行只是这些交错的一个**子集** (指令可交错, 但不会真正同时), 所以仍正确. 反过来不成立: 关中断在单核可互斥, 多核上别的核照样进临界区 ([D12/T4]).

  **(b) FALSE.** 「当且仅当」把「两个写者」也算成允许, 违反写者独占: 写者必须同时排斥读者和其他写者. 正确条件: X 与 Y 可并发 **iff 两者都是读者**; 任何含写者的访问都必须独占 ([D19/T14]).

  **(c) FALSE.** 信号量**没有 owner**: `sem_wait` 与 `sem_post` 不必由同一线程执行; A `wait`、B `post` 是合法的 (事件通知/join/顺序同步). 真正导致错误是「永远没人 post」, 不是「等待者自己没 post」. mutex 才有 owner ([D16]).

  **(d) FALSE.** CV **不记历史**: `signal` 时若队列为空, 信号直接丢失; Y 之后 `wait` 仍阻塞. 这正是必须用 `while` 重查的原因 ([D15/T10]).

  **(e) TRUE.** 信号量**记计数**: `post` 把值加 1, 即使无人等待也保存; Y 后来 `wait` 看到值 $>0$, 减 1 后立即返回 ([D16/T10]).

  **英文速写** (考场上可直接用):

  > (a) TRUE. Every multicore execution is a superset of single-core interleavings; the converse fails because disabling interrupts only stops the local core.
  > (b) FALSE. Two writers would then access the resource concurrently; a writer must exclude both readers and other writers.
  > (c) FALSE. A semaphore has no owner; one thread may wait while another posts, as in event notification or join.
  > (d) FALSE. A condition variable keeps no history; a signal with an empty wait queue is lost, so the later wait still blocks.
  > (e) TRUE. A semaphore is a counter; post increments it even with no waiter, so the later wait succeeds immediately.

- **为什么用这个技巧**: 五题共用一条主线「记不记历史 + 有没有 owner」; 把每条陈述映射到「原语的哪个性质」, 理由自然出来, 不用逐题硬背.
- **变体**:
  - `2021 Q1(2)`: 5 条并发陈述挑错 (答案 B/C/D/E); 涉及「单核仍需锁」「线程独立栈 ≠ 数据不可见」「持锁期间可被抢占」「无锁写不会 trap」.
  - `2021 Q1(7)`: 信号量初值判断 (答案 B/C/G); 涉及 `empty=N` 而非 1、`post` 永不阻塞.
  - `题集06 练1`: A `+10` / B `-25` 非原子, 终值区间 $[-25,10]$; 用「丢失更新」判.
  - `题集07 练5`: 关中断为何多核无效; 用 per-core mask 判.
- **易错**:
  1. 只写 True/False 不写理由 → 0 分 (题面明文).
  2. (d)(e) 互换: CV 无记忆, sem 有计数; 「先 signal」丢, 「先 post」不丢.
  3. (b) 把「都写」也当成可并发; 写者必须独占, 只有「都读」可并发.
  4. (c) 把 mutex 的 owner 规则套到信号量上.
  5. (a) 的理由只说「多核更难」, 没给「单核是子集」或「关中断反例」.
- **关联**: §1 D12, D15, D16, D19; §2 T4, T10, T14.

### A6. pthread 生命周期: 真并行、join 返回值与「假并行」

- **识别信号**: 读代码问「输出是什么」「是否真正并行」「哪里会出错」; 出现 `pthread_create` + `pthread_join` 交替、`return &local`、`main` 直接 `return 0`.
- **技巧要点**: **先都 create, 再都 join** 才可能重叠; create 后立刻 join 等价于函数调用 (假并行). 返回值放**堆**或写进 `arg` 指向的共享结构, **不要** `return &local`. `main` 的 `return 0` 等价 `exit(0)`, 会杀掉整个进程; 必须 join 或 `pthread_exit`.
- **做法**:
  1. 找 `create/join` 的配对: 若 `create(A); join(A); create(B); join(B)`, 标「串行/假并行」.
  2. 找 `join` 的第二参: `void **`; 不关心传 `NULL`; 取回值要 cast.
  3. 找 `return` 的地址: `&local` 是悬空; `malloc` 或 `arg->field` 才对.
  4. 找 `main` 的退出: 没有 join 且 `return 0` → 进程提前结束.
  5. 找参数生命周期: `arg` 指向的栈变量必须在 join 前一直有效.
- **完整例题** (自拟, 按 `Tut03 Part I–II` 口径):

  **题目** (自拟, 中文):

  > 下面程序想并行计算两个数组的元素和, 再打印总和.
  >
  > ```c
  > #include <pthread.h>
  > #include <stdio.h>
  >
  > typedef struct { const int *a; int n; long sum; } Task;
  >
  > void *worker(void *arg) {
  >     Task *t = (Task *)arg;
  >     long s = 0;
  >     for (int i = 0; i < t->n; i++) s += t->a[i];
  >     t->sum = s;
  >     return NULL;
  > }
  >
  > int main(void) {
  >     int a[4] = {1, 2, 3, 4}, b[4] = {5, 6, 7, 8};
  >     Task x = {a, 4, 0}, y = {b, 4, 0};
  >     pthread_t t1, t2;
  >
  >     pthread_create(&t1, NULL, worker, &x);
  >     pthread_join(t1, NULL);
  >     pthread_create(&t2, NULL, worker, &y);
  >     pthread_join(t2, NULL);
  >
  >     printf("%ld\n", x.sum + y.sum);
  >     return 0;
  > }
  > ```
  >
  > (a) 这段程序是否真正并行? 输出是多少?
  > (b) 改成真并行 (只改 `main` 的 create/join 顺序).
  > (c) 若 `worker` 改成 `long local = 0; ... return &local;`, `join` 方读到什么? 应怎么改?
  > (d) 若 `main` 删掉两次 `pthread_join` 直接 `return 0`, 可能观察到什么?

  **中文翻译**: 本题为中文自拟, 题面即中文; 对应 Tut03 Part I 的 create/join 与返回值模式.

  **解析**:

  **(a)** **不是真并行**: `join(t1)` 阻塞到 T1 结束才返回, 之后才 `create(t2)`; 两个 worker 的区间不重叠, 总时间是 $t_1+t_2$ ([T3]). 输出 `10 + 26 = 36`, 但顺序固定、没有加速.

  **(b)** 先 create 两个, 再 join 两个:

  ```c
  /* 接题面的 Task 与 worker */
  int main(void) {
      int a[4] = {1, 2, 3, 4}, b[4] = {5, 6, 7, 8};
      Task x = {a, 4, 0}, y = {b, 4, 0};
      pthread_t t1, t2;

      pthread_create(&t1, NULL, worker, &x);   /* 先都 create */
      pthread_create(&t2, NULL, worker, &y);
      pthread_join(t1, NULL);                  /* 再都 join */
      pthread_join(t2, NULL);

      printf("%ld\n", x.sum + y.sum);          /* 36 */
      return 0;
  }
  ```

  两个 worker 可重叠 (有足够核时并行), 总时间约 $\max(t_1,t_2)$; 输出仍是 36.

  **(c)** `return &local` 返回的是 `worker` 栈帧上的地址; 线程返回后栈帧销毁, `join` 方拿到**悬空指针**, 读到垃圾 (可能「有时对」). 正确做法二选一:

  ```c
  /* 方案 1: 写进 arg 指向的共享结构 (本题已这么做) */
  t->sum = s;  return NULL;

  /* 方案 2: 堆上分配, join 方 free */
  long *r = malloc(sizeof(long));
  *r = s;
  return r;
  /* main: long *r; pthread_join(t1, (void **)&r); ... free(r); */
  ```

  **(d)** `main` 的 `return 0` 等价 `exit(0)`, 终止**整个进程**, 包括还没跑完的 worker; `x.sum`/`y.sum` 可能仍是 0 或部分值, 输出不确定. 必须 join 每条可 join 线程, 或 `main` 自己 `pthread_exit`.

- **为什么用这个技巧**: 线程 API 的bug 几乎都集中在三处: **创建/等待的顺序** (假并行)、**参数/返回值的生命周期** (悬空指针)、**主线程提前退出** (进程被杀). 把这三处当检查表, 读代码题就能逐行定位.
- **变体**:
  - `Tut03 Part I`: 两 worker 各打印; 先 create 再 join; `pthread_self`/`pthread_exit`/`pthread_cancel`.
  - `Tut03 Part II`: `counter++` 无锁丢更新; 加 mutex 后终值 $2N$.
  - `题集06 练2` (线程切换为何便宜), `练3` (join 返回值), `练4` (`clone`/LWP): 都是生命周期/切换的变体.
  - `2021 Q1(2) D`: 「线程有独立栈 ⇒ 它对全局的修改不可见」是错的; 独立栈只说明局部变量私有.
- **易错**:
  1. `create(A); join(A); create(B); join(B)` 说成「并行」.
  2. `return &local` 说成「返回值是 long, 没问题」.
  3. `main` 不 join 直接 `return 0` 说成「只结束主线程」.
  4. 把 `pthread_t` 当整数打印/比较.
  5. 参数传局部变量地址, 创建者返回后线程才读.
- **关联**: §1 D4 (create), D5 (join/exit/detach); §2 T3 (假并行).

## 2. 证明 archetypes

### P1. 给定锁满足互斥/前进/有界等待 (three requirements, one by one)

- **陈述**: 设锁用票据锁 (ticket lock) 实现: `ticket` 与 `turn` 初值 0; `lock` 执行 `myturn = FetchAndAdd(&ticket)` 后自旋等 `turn == myturn`; `unlock` 执行 `turn = turn + 1`. 假设 `FetchAndAdd` 原子、`ticket` 不溢出、线程数有限. 证明它满足**互斥 (mutual exclusion)**、**前进 (progress)**、**有界等待 (bounded waiting)**.
- **证明思路**:
  1. 把「进入临界区」等价为「通过 `turn == myturn` 的自旋」; 每个线程的 `myturn` 唯一.
  2. **互斥**: 反设两线程同时在 CS; 它们的 `myturn` 不同, 但 `turn` 只有一个值, 不可能同时等于两个不同的数 ⇒ 矛盾.
  3. **前进**: 若 CS 空闲且有人想进, 设当前 `turn = t`; 领到号 $t$ 的线程是唯一的, 它一旦被调度就能通过自旋 (因为 `turn == myturn`), 进入 CS. 锁空闲意味着没有别人持有, 故不会永久阻塞.
  4. **有界等待**: 线程拿到号 $m$ 后, `turn` 从当前值每次 `unlock` 加 1; 在它之前最多有 $m - \text{当前 } turn$ 个号需要服务; 每个 CS 都会结束并 `unlock`, 故等待的 CS 数有上界 $m - \text{当前 } turn$.
  5. 结论: 三要求全满足; 对照 TAS 自旋锁: 互斥/前进成立, 但有界等待不成立 (存在永远抢不到的调度序列, [T6]).
- **关键步骤**:
  1. **唯一性**: `FetchAndAdd` 原子返回旧值, 故号唯一且单调.
  2. **单值门**: `turn` 是单个整数, 任一时刻至多一个号等于它 ⇒ 互斥.
  3. **叫号单调**: `unlock` 使 `turn` 恰好 +1, 依次经过每个号 ⇒ 无跳过、无饥饿.
  4. **有界**: 等待上界 = 号差; 每个 CS 有限 ⇒ 有限.
- **考法**: 「评价这个锁实现」「它满足三要求吗」「为什么 ticket lock 比 TAS 公平」. 答题按 3 条逐条写, 每条一句结论 + 一句理由; 最后补一句 TAS 的反例.
- **来源**: `OSTEP Ch.28 §28.11`; `Lec08` 命题 3.4 推论 (要公平需排队机制/ticket lock); 对照 `Lec08` 命题 3.2 (TAS 互斥), 命题 3.4 (自旋无有界等待).
- **关联**: §1 D10 (TAS/CAS/FAA/ticket), D11 (自旋), D8 (三要求); §2 T5, T6, T7.

### P2. 信号量版有界缓冲的不变式 (`empty + full = N`, 不越界, 不取空)

- **陈述**: 容量 $N$ 的环形缓冲, 三个信号量 (semaphore) `empty=N, full=0, mutex=1`; 生产者执行 `wait(empty) → wait(mutex) → put → post(mutex) → post(full)`, 消费者执行 `wait(full) → wait(mutex) → get → post(mutex) → post(empty)`. 设 `count` 为当前数据个数. 证明: ①在临界区外的稳定时刻 `empty + full = N`; ②`0 <= count <= N`, 永不覆盖未取数据、永不取空; ③对 `buffer/in/out/count` 的访问互斥.
- **证明思路**:
  1. 定义稳定时刻: 没有线程处于 `put/get` 临界区内, 也没有线程正卡在「已 `wait` 资源、未 `post` 对方」之间.
  2. 初始: `empty=N, full=0, count=0`, 故 `empty+full=N`, `0<=count<=N`.
  3. 归纳步 (生产者完成一次): 进入前 `empty=E`, `full=F`, `count=C`, 且 $E=N-C$, $F=C$. `wait(empty)` 成功后 `E>0`, 占一个空位; `put` 使 `C'=C+1`; `post(full)` 使 `F'=F+1`. 于是 `empty+full` 仍为 $N$, `C'<=N` (因为 $C<N$).
  4. 归纳步 (消费者完成一次): 对称, `C'=C-1>=0`, 和不变.
  5. 安全性: 生产者只有 `wait(empty)` 返回后才写, 返回意味着拿到一个真实空位 ⇒ 不覆盖; 消费者只有 `wait(full)` 返回后才读, 返回意味着有真实数据 ⇒ 不取空.
  6. 互斥: `buffer/in/out/count` 的每次访问都在 `mutex` 的 `wait/post` 之间; 二值信号量只允许一个线程通过 ⇒ 不重叠.
- **关键步骤**:
  1. **资源计数与真实数量对应**: 稳定时刻 `empty = N - count` (空位数), `full = count` (已填数); 故和为 $N$.
  2. **临界区内有「在途」一格**: 生产者 `wait(empty)` 后、`post(full)` 前, 该格既不算 empty 也不算 full, 故 `empty+full` 可短暂为 $N-1$; 若有线程阻塞在 `wait(empty)`/`wait(full)`, 信号量可能为负, 该时刻同样不属于稳定点 (负值的绝对值是等待者数, [D16]), 这不影响安全性, 只是不变式要在稳定时刻陈述.
  3. **次序**: 资源 `wait` 在 `mutex` 外; 若先 `wait(mutex)`, 满/空时持锁睡眠, 对方无法 `post` ⇒ 死锁 ([T17]).
  4. **边界**: $N=1$ 时退化为单格; 多个生产者/消费者仍成立 (每个线程各自 `wait`/`post`); `sem_post` 永不阻塞.
- **考法**: 「证明该解法不会溢出/不会取空」「写出初值并证明不变式」「为什么 `mutex` 不能省」「为什么先等资源再拿锁」. 答题按「初始 + 归纳 + 安全性 + 互斥」四段写, 每段 1–2 句.
- **来源**: `Lec08` 命题 7.3 (不变式), 命题 7.1 (记计数), §11 (次序死锁); `OSTEP Ch.31 §31.4`.
- **关联**: §1 D16, D18; §2 T13, T17.

## 3. 30 秒决策表

| 题面信号 | 先试 | 完整例题 | 备注 |
|---|---|---|---|
| 「一次放/取 $k$ 个」「$k$ 因线程而异」 | A1 | `2023 Q5` | `while (count+k>N)` / `while (count<k)` + `broadcast` |
| 「coffee」「没咖啡就等」「补货通知」 | A1 变体 | `2021 Q3(3)` | 同一 CV 模板; `while (coffee==0)` + `broadcast` |
| 「信号量初值」「谁 post」「join 式等待」 | A2 | 自拟 3-worker | 顺序 0, 互斥 1, `empty=N`, `full=0` |
| 「`empty+full` 不变式」「不越界/不取空」 | P2 | 信号量缓冲 | 稳定时刻 + 归纳 |
| 「读者写者」「谁饿死」「写者优先」 | A3 | `PS02 Q2` | 首读者锁、末读者放; turnstile 改写 |
| 「两把锁」「transfer」「相反顺序」 | A4 | `PS02 Q1` | 全序加锁 / trylock 回退 |
| 「T/F 5 题」「必须说明理由」 | A5 | `2023 Q2` | 判真伪 → 机制 → 反例 |
| 「create/join」「是否并行」「返回值」 | A6 | 自拟 2-array | 先 create 再 join; 返回堆/结构 |
| 「评价锁的三要求」 | P1 | ticket lock | 逐条: 互斥/前进/有界等待 |
| 「死锁四条件」「银行家」「哲学家资源图」 | — | — | `cross-ref Part04` |

## 附录 A: 源题索引

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut03 | Part I | `create/join/self/exit/cancel`; 先 create 再 join | A6 | 变体 |
| Tut03 | Part I | 假并行 (`create–join–create–join`) | A6 | 变体; 完整例题 (自拟) 同型 |
| Tut03 | Part II | `counter++` 丢失更新; mutex 修复 | A5, P1 | 变体 |
| Tut03 | Part III | `done[]` + CV + `while`; 两 worker | A1 | 变体 |
| Tut03 | Ref A/B/C | C11 atomics; local vs static; cancellation | A6 | 变体 |
| Tut04 | Recap | pthread 生命周期; race; mutex | A6, A5 | 变体 |
| Tut04 | Part I | `sem_init/wait/post/destroy`; trywait/getvalue | A2 | 变体 |
| Tut04 | Part II | lost signal: sem 记计数 vs CV 不记 | A2 | 自拟例题 (Tut04 Part II 口径) |
| Tut04 | Part III | PA2 Jacobi: master/worker 同步 | A2 | 变体 (计数信号量/屏障式) |
| PS02 | Q1 | `transfer` 死锁; 锁序/`trylock`/全局锁 | A4 | **完整例题** |
| PS02 | Q2 | 读者优先写者饥饿; CV/turnstile 改写 | A3 | **完整例题** |
| PS02 | Q3 | 银行家算法 / 死锁恢复 | — | `cross-ref Part04` |
| 2023 Final | Q2(a)–(e) | 并发 T/F 5×2: 单核/多核, 写者独占, sem owner, CV 历史, sem 计数 | A5 | **完整例题** |
| 2023 Final | Q5 | 有界缓冲一次 $k$ 个: 谓词 + `while` + `broadcast` | A1 | **完整例题** |
| 2021 Final | Q1(2) | 并发陈述 5 条挑错 (答案 B/C/D/E) | A5 | 变体 |
| 2021 Final | Q1(7) | 信号量初值判断 (答案 B/C/G) | A5, A2 | 变体 |
| 2021 Final | Q3(1) | coffee 便条解 | A4 | 变体 (互斥, 非锁实现) |
| 2021 Final | Q3(2) | coffee mutex 解 | A4 | 变体 (`lock; if(coffee==0) Buy; unlock`) |
| 2021 Final | Q3(3) | coffee 锁 + CV 解 | A1 | 变体 (CV 模板) |
| 题集06 | P1 | `x++` 非原子/丢失更新 | A5 | 变体 |
| 题集06 | P2 | 临界区需互斥, 非仅单条原子指令 | P1 | 变体 |
| 题集06 | 练1 | A `+10` / B `-25`, 终值范围 $[-25,10]$ | A5 | 变体 |
| 题集06 | 练2 | 线程切换为何比进程便宜 | A6 | 变体 |
| 题集06 | 练3 | `join` 返回值生命周期 | A6 | 变体 |
| 题集06 | 练4 | Linux `clone` / LWP | A6 | 变体 |
| 题集07 | P1 | TAS 自旋锁互斥 | P1 | 变体 |
| 题集07 | P2 | CAS 自旋锁互斥 | P1 | 变体 |
| 题集07 | P3 | 单核自旋死锁 | A4 | 变体; 理论 cross-ref Part04 |
| 题集07 | P4 | CV 必须 `while` (Mesa) | A1 | 变体 |
| 题集07 | P5 | sem 缓冲先 wait 资源再 wait mutex | A2, P2 | 变体 |
| 题集07 | P6 | 二值信号量等价于 mutex | A2 | 变体 |
| 题集07 | 练1 | 交换 `sem_wait` 顺序 → 死锁 | A2 | 变体 |
| 题集07 | 练2 | 读者-写者写者饥饿 | A3 | 变体 |
| 题集07 | 练3 | 顺序同步: T1 等 T2/T3 | A2 | 变体 |
| 题集07 | 练4 | 批量 $k$ 为何 `broadcast` | A1 | 变体 |
| 题集07 | 练5 | 关中断为何多核无效 | A5 | 变体 |

**附录 A 行数**: 38 行 (含表头 2 行; 数据行 36).

## 附录 B: 技巧覆盖表

| 技巧 | A/P | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| CV 谓词等待 + `while` + `broadcast` (批量 $k$) | A1 | `2023 Q5` | 4 | covered |
| 信号量初值/次序/顺序同步 | A2 | 自拟 3-worker | 6 | covered |
| 读者-写者首末转换 + turnstile | A3 | `PS02 Q2` | 2 | covered |
| 锁序/全序加锁/trylock 回退 | A4 | `PS02 Q1` | 4 | covered |
| 并发 T/F 三行式 | A5 | `2023 Q2` | 4 | covered |
| pthread 生命周期/假并行/返回堆 | A6 | 自拟 2-array | 4 | covered |
| 三要求逐条证明 | P1 | ticket lock | 3 | covered |
| 信号量缓冲不变式归纳 | P2 | 信号量缓冲 | 3 | covered |

**自检**: 每个 A 恰好一道完整例题; CV 代码题均含声明/初值/`while`/`broadcast`/`unlock`, sem/mutex 代码含声明/初值/配对的 `wait-post`; PP 题解析自足 (不依赖 PP 文档); 同型题只进变体; 死锁理论统一 cross-ref Part04.
