# Tut09 — 总结

- **源**: `tut/Tut09.pdf` (Tutorial 9; 自 `TUT9-Q.pdf` 归位) + **官方 sol** `tut/Tut09 sol.pdf` (2026-11-20 入库)
- **课程**: MATH2241; [scope: Ch4] (MVT / Darboux / Lipschitz; 对齐 Test2)
- **注**: 与旧版误入库的「一致连续 Tut」无关; 后者已按官方编号改回 `Tut07`

---

## 1. 三阶导零点

$f$ 三阶可微, $a<b$, $f(a)=f(b)=f'(a)=f'(b)=0$. 证存在 $c\in(a,b)$ 使 $f'''(c)=0$.

**思路**: 对 $f$ 在 $[a,b]$ 用 Rolle $\Rightarrow$ 存在 $\xi$ 使 $f'(\xi)=0$. 再对 $f'$ 在有端点 $a,\xi$ 与 $\xi,b$ (或含 $f'(a)=f'(b)=0$) 反复 Rolle, 得到 $f''$ 的两个零点, 再对 $f''$ 用 Rolle 得 $f'''(c)=0$.

---

## 2. MVT + Darboux 得 $f'(c)=3/2$

$f$ 在 $[2,4]$ 连续, $(2,4)$ 可微; $f(2)=1$, $f(3)=3$, $f(4)=3$.

**思路**: MVT 在 $[2,3]$ 得某点 $f'=2$; 在 $[3,4]$ 得某点 $f'=0$. 由 Darboux, $f'$ 取遍 $0$ 与 $2$ 之间一切值, 故有 $c$ 使 $f'(c)=3/2$.

---

## 3. $f''$ 有界 $\Rightarrow$ $f$ 一致连续; 逆?

**思路**: $|f''|\le M$ $\Rightarrow$ 由 MVT, $|f'|$ 局部受控进而 $|f(x)-f(y)|\le K|x-y|$ (或先证 $f'$ 有界再 Lip). 逆命题一般假: 可构造一致连续但 $f''$ 无界的例子 (需小心定义域).

---

## 4. $f''\le 2$ 且边值条件 $\Rightarrow$ $f(x)=x^2$

$f(0)=f'(0)=0$, $f(1)=1$, $f''\le 2$ on $(0,1)$.

**思路**: 考虑 $g(x)=f(x)-x^2$. 则 $g(0)=g'(0)=0$, $g(1)=0$, $g''=f''-2\le 0$. 用 Taylor / MVT 论证 $g\ge 0$ 与 $g\le 0$ (或最大原理式讨论), 得 $g\equiv 0$.

---

## 5. Lipschitz $\Leftrightarrow$ $f'$ 有界 (可微设定)

(a) Lip $\Rightarrow$ $|f'|\le M$ (差商有界取极限).
(b) $|f'|\le M$ $\Rightarrow$ MVT $\Rightarrow$ Lip 常数 $M$.

---

## 6. 加权和为零 $\Rightarrow$ 多项式在 $(0,1)$ 有根

$\sum_{k=0}^n \frac{a_k}{(k+1)(k+2)}=0$ $\Rightarrow$ $p(x)=\sum a_k x^k$ 在 $(0,1)$ 有根.

**思路**: 注意 $\frac{1}{(k+1)(k+2)}=\int_0^1 t^{k+1}(1-t)\,dt$ 或对 $F(x)=\int_0^x p$ / 相关原函数用 Rolle: 构造 $G(x)=\sum a_k\frac{x^{k+2}}{(k+1)(k+2)}$ (或等价积分形式), 使 $G(0)=G(1)=0$, 再 Rolle.

---

## 做题顺序

Q5 热身 → Q2 (MVT+Darboux, Test2 高频) → Q1 / Q6 (反复 Rolle) → Q3–Q4.
