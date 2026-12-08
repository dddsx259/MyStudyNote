# Question 1

## (a)

**说明**: 两把锁的获取顺序相反, 形成循环等待, 结果是死锁, 不是数据竞争. 余额更新本身仍在两把锁之内.

**Answer**:

> Deadlock. Thread 1 can hold `account_A.lock` while waiting for `account_B.lock`, and Thread 2 can hold `account_B.lock` while waiting for `account_A.lock`. Each thread waits for the lock held by the other, so both transfers block forever.

### (b)

**说明**: 下面这条交错就够. 关键是每个线程都先拿到自己的第一把锁, 再去等对方已经持有的锁.

**Answer**:

> 1. Thread 1 calls `pthread_mutex_lock(&account_A.lock)` and obtains it.
> 2. A context switch occurs before Thread 1 locks B.
> 3. Thread 2 calls `pthread_mutex_lock(&account_B.lock)` and obtains it.
> 4. Thread 2 calls `pthread_mutex_lock(&account_A.lock)` and blocks, because Thread 1 holds A.
> 5. Thread 1 resumes, calls `pthread_mutex_lock(&account_B.lock)`, and blocks, because Thread 2 holds B.
>
> Thread 1 holds A and waits for B; Thread 2 holds B and waits for A. This is circular wait, so the deadlock in (a) has occurred.

### (c)

**说明**: 交稿用 Answer A. 按账户 `id` 的全序加锁, 破坏循环等待 (circular wait). 假设 `id` 唯一; 更新余额时两把锁都仍持有, 所以仍然线程安全. Answer B, C 也能消除这个死锁, 不必一并交上去.

**Answer A** (交这一份):

```c
void transfer(Account *from, Account *to, int amount) {
    Account *first  = (from->id < to->id) ? from : to;
    Account *second = (from->id < to->id) ? to   : from;

    pthread_mutex_lock(&first->lock);
    pthread_mutex_lock(&second->lock);

    if (from->balance >= amount) {
        from->balance -= amount;
        to->balance += amount;
    }

    pthread_mutex_unlock(&second->lock);
    pthread_mutex_unlock(&first->lock);
}
```

> Assume account ids are unique. Every transfer then locks the two distinct accounts in increasing `id` order, so a thread never waits for a lower id while holding a higher id. The wait-for relation is acyclic, and the opposite-order deadlock in (a) cannot occur. Both locks are still held while the balances are updated, so the transfer remains mutually exclusive and thread-safe. Locks are released in the reverse order.

**Answer B** (备选, 不交): `trylock` 拿不到第二把锁就放开第一把再重试, 破坏持有并等待. 可能活锁, 不如 A.

```c
void transfer(Account *from, Account *to, int amount) {
    for (;;) {
        pthread_mutex_lock(&from->lock);
        if (pthread_mutex_trylock(&to->lock) == 0)
            break;
        pthread_mutex_unlock(&from->lock);
    }

    if (from->balance >= amount) {
        from->balance -= amount;
        to->balance += amount;
    }

    pthread_mutex_unlock(&to->lock);
    pthread_mutex_unlock(&from->lock);
}
```

> If the second lock is busy, the thread releases the first lock and retries, so it never waits while holding a lock. Deadlock is prevented. Two threads can theoretically keep retrying (livelock), so ordered locking is preferable.

**Answer C** (备选, 不交): 一把全局锁. 正确, 但所有转账串行.

```c
pthread_mutex_t transfer_lock = PTHREAD_MUTEX_INITIALIZER;

void transfer(Account *from, Account *to, int amount) {
    pthread_mutex_lock(&transfer_lock);
    if (from->balance >= amount) {
        from->balance -= amount;
        to->balance += amount;
    }
    pthread_mutex_unlock(&transfer_lock);
}
```

> One global lock removes any cycle among per-account locks and keeps the balance update atomic. Concurrency among transfers on disjoint accounts is lost.

---

## Question 2 — Synchronization Control

### (a)

**说明**: 课堂这份是读者优先. 只要还有读者在读, 新读者不必等 `semMutex`, 写者可能永远进不去.

**Answer**:

> The solution is reader-preferring and can starve writers. A writer must pass `sem_wait(semMutex)` before writing, and the first active reader holds `semMutex` until `readcount` returns to 0. Later readers only increment `readcount` under `readMutex`; they do not wait on `semMutex`. If readers keep arriving while a writer is blocked on `semMutex`, `readcount` never reaches 0, so `semMutex` is never posted and that writer waits forever.

### (b)(i)

**说明**: 能解决 (a). 写者进 `StartWrite` 时先把 `waiting_writers` 加 1; 新读者看到 `waiting_writers > 0` 就在 `OkRead` 上等待, 不能再插到写者前面. 已在里面的读者会读完, 最后一个读者 `signal(OkWrite)`, 写者才能进入.

**Answer**:

> Yes. In `StartWrite` a writer increments `waiting_writers` before it waits, and `StartRead` waits while `waiting_writers > 0` or `writerIn > 0`. Once a writer is waiting, new readers cannot enter and cannot keep `numReader` above 0. Existing readers drain; the last reader signals `OkWrite`; the writer then sets `writerIn = 1` and enters. That removes the writer starvation of part (a).

### (b)(ii)

**说明**: 公平性换成了写者优先, 不是先来先服务. 写者连续到达时, `EndWrite` 只 `signal(OkWrite)`, 不 `broadcast(OkRead)`, 读者可能饿死. `cond_signal` 也不保证写者之间的唤醒顺序.

**Answer**:

> The policy is writer-preferring, not FIFO, and not fair to readers. A new reader waits whenever a writer is active or any writer is already waiting. If writers continue to arrive, `waiting_writers` stays positive, so `EndWrite` signals `OkWrite` and does not broadcast `OkRead`; readers can starve. Wakeups from `cond_signal` also have no defined order, so waiting writers are not served FIFO either. The code fixes unfairness to writers by allowing unfairness to readers.

---

## Question 3 — Deadlock

初始持有: P1=`E`, P2=无, P3=`B`, P4=`C`, P5=`D`. Available = `{A, F, G}`. 资源都是单实例. P5 的 Request 2 是一次原子地拿 `(F, G)`.

### 3.1

**说明**:

| Step | 选谁 | 为什么 | before | after |
|---:|---|---|---|---|
| 1 | P1 拿 F | 题面给定. 此时若把 A 给 P2 会不安全 | `{A, F, G}` | `{A, G}` |
| 2 | P1 拿 A 并结束 | 只有 P1 安全; 释放 E, F, A | `{A, G}` | `{A, E, F, G}` |
| 3 | P2 拿 A | P2 与 P5 都安全, PID 更小 | `{A, E, F, G}` | `{E, F, G}` |
| 4 | P5 拿 E | 只剩 P5 能立刻满足 | `{E, F, G}` | `{F, G}` |
| 5 | P5 原子拿 (F, G) 并结束 | 释放 D, E, F, G | `{F, G}` | `{D, E, F, G}` |
| 6 | P4 拿 D | 只剩 P4 | `{D, E, F, G}` | `{E, F, G}` |
| 7 | P4 拿 E 并结束 | 释放 C, D, E | `{E, F, G}` | `{C, D, E, F, G}` |
| 8 | P3 拿 C | 只剩 P3 | `{C, D, E, F, G}` | `{D, E, F, G}` |
| 9 | P3 拿 D 并结束 | 释放 B, C, D | `{D, E, F, G}` | `{B, C, D, E, F, G}` |
| 10 | P2 拿 B 并结束 | 释放 A, B | `{B, C, D, E, F, G}` | `{A, B, C, D, E, F, G}` |

Step 2 不能选 P2: P1 还拿着 E, P5 拿不到 E; A 又给了 P2, 会形成 3.2 的环. Step 3 可以选 P2, 因为 E, F, G 仍空闲, P5 能先跑完并放开 D, 后面 P4, P3, P2 都能结束.

**Answer**:

> After a grant that is a process's second request, that process finishes and releases every resource it holds. The "after Grant" column includes that release. Rows 11–15 are unused.

| Step | Selected Process | Resource Available before Grant | Resource Available after Grant |
|---:|---|---|---|
| 1 | P1 | {A, F, G} | {A, G} |
| 2 | P1 | {A, G} | {A, E, F, G} |
| 3 | P2 | {A, E, F, G} | {E, F, G} |
| 4 | P5 | {E, F, G} | {F, G} |
| 5 | P5 | {F, G} | {D, E, F, G} |
| 6 | P4 | {D, E, F, G} | {E, F, G} |
| 7 | P4 | {E, F, G} | {C, D, E, F, G} |
| 8 | P3 | {C, D, E, F, G} | {D, E, F, G} |
| 9 | P3 | {D, E, F, G} | {B, C, D, E, F, G} |
| 10 | P2 | {B, C, D, E, F, G} | {A, B, C, D, E, F, G} |

> Step 1 is given: P1 receives F. Granting A to P2 at this point is unsafe, because P1 still holds E, so P5 cannot obtain E, and P1 then waits for A. Step 2 therefore grants A to P1; P1 finishes and releases A, E, and F. At step 3 both P2 (request A) and P5 (request E) are safe; the smaller PID is P2. P5 can still take E and then (F, G), finish, and release D, after which P4, P3, and P2 finish in that order.

### 3.2

**说明**: 第一步强制给 P2 的 A, Available 变为 `{F, G}`. 之后谁能拿就给谁, 平局取最小 PID, 于是 P1 拿到 F, Available 变为 `{G}`. 没人能再前进.

| 进程 | 持有 | 正在等 | 等的资源在谁手里 |
|---|---|---|---|
| P1 | E, F | A | P2 |
| P2 | A | B | P3 |
| P3 | B | C | P4 |
| P4 | C | D | P5 |
| P5 | D | E | P1 |

**Answer**:

> `P1 -> A -> P2 -> B -> P3 -> C -> P4 -> D -> P5 -> E -> P1`

### 3.3 (a)

**说明**: 环上五个进程都在, 最小 PID 是 P1. 死锁时 P1 持有 E 和 F, 空闲只剩 G. Abort 后 P1 放开 E 和 F. A 仍在 P2 手里.

**Answer**:

> P1 is aborted. It is the smallest process ID in the cycle, and at the deadlock it holds E and F. After those resources are released, Available = `{E, F, G}`. A is still held by P2.

### 3.3 (b)

**说明**: P1 重启后的请求顺序是启动分配 E, 然后 Request 1 = F, 然后 Request 2 = A. 仍用 3.1 的安全规则, 不是 3.2 的"能给就给".

Abort 刚结束时不能把 E 给 P1: P4 还持有 C 并且最终要 E, 给了 P1 之后只剩 P1 能拿 F, 系统必然回到原来的环. 所以先让 P5 拿 E, 再原子拿 (F, G) 结束; 接着 P4 拿 D 和 E 并结束. P4 放开 C 之后, 把 E 给 P1 是安全的, 因为 P3 要的是 C 和 D, 不需要 E. P1 与 P3 都安全, 取最小 PID, 所以 P1 先拿回 E, 再拿 F. 然后 P3, P2 结束, 最后 P1 拿到 A 并释放 E, F, A.

| Step | 选谁 | before | after |
|---:|---|---|---|
| 1 | P5 拿 E | `{E, F, G}` | `{F, G}` |
| 2 | P5 原子拿 (F, G) 并结束 | `{F, G}` | `{D, E, F, G}` |
| 3 | P4 拿 D | `{D, E, F, G}` | `{E, F, G}` |
| 4 | P4 拿 E 并结束 | `{E, F, G}` | `{C, D, E, F, G}` |
| 5 | P1 拿启动资源 E | `{C, D, E, F, G}` | `{C, D, F, G}` |
| 6 | P1 拿 F | `{C, D, F, G}` | `{C, D, G}` |
| 7 | P3 拿 C | `{C, D, G}` | `{D, G}` |
| 8 | P3 拿 D 并结束 | `{D, G}` | `{B, C, D, G}` |
| 9 | P2 拿 B 并结束 | `{B, C, D, G}` | `{A, B, C, D, G}` |
| 10 | P1 拿 A 并结束 | `{A, B, C, D, G}` | `{A, B, C, D, E, F, G}` |

**Answer**:

> After the abort, P1 has no resources. It must acquire its startup allocation E, then F, then A. The same safe-selection rule as in Question 3.1 is used. Rows 11–15 are unused.

| Step | Selected Process | Resource Available before Grant | Resource Available after Grant |
|---:|---|---|---|
| 1 | P5 | {E, F, G} | {F, G} |
| 2 | P5 | {F, G} | {D, E, F, G} |
| 3 | P4 | {D, E, F, G} | {E, F, G} |
| 4 | P4 | {E, F, G} | {C, D, E, F, G} |
| 5 | P1 | {C, D, E, F, G} | {C, D, F, G} |
| 6 | P1 | {C, D, F, G} | {C, D, G} |
| 7 | P3 | {C, D, G} | {D, G} |
| 8 | P3 | {D, G} | {B, C, D, G} |
| 9 | P2 | {B, C, D, G} | {A, B, C, D, G} |
| 10 | P1 | {A, B, C, D, G} | {A, B, C, D, E, F, G} |

> Immediately after the abort, granting E to P1 is unsafe: P4 still holds C and will need E, and the only legal continuation gives F to P1, which rebuilds the cycle. P5 is safe, so P5 receives E and then (F, G) and releases D, E, F, and G. P4 then receives D and E and releases C, D, and E. Granting startup E to P1 is now safe, because P3 needs only C and D and can finish without E; P2 can then take B and release A. P1 and P3 are both safe, so the smaller PID, P1, receives E and then F. P3 and P2 finish, and P1 finally receives A and releases A, E, and F.
