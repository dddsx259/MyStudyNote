### 1.  TUT03 P1(d)
+ Question: $f$ 可微凸, $p$ 为下降方向, $\alpha$ 满足 Armijo 条件 $f(x+\alpha p)\le f(x)+c_A\alpha\nabla f(x)^T p$. 求证 $\alpha/2$ 也满足 Armijo.
+ good idea:
  + 用中点凸性 (可微凸 $\Rightarrow$ 凸): $f(x+\frac\alpha2 p)\le \frac12 f(x)+\frac12 f(x+\alpha p)$
  + 再把 Armijo 条件代入右端的 $f(x+\alpha p)$: $\le \frac12 f(x)+\frac12[f(x)+c_A\alpha\nabla f(x)^T p]=f(x)+\frac{c_A\alpha}{2}\nabla f(x)^T p$, 即 $\alpha/2$ 的 Armijo 形式
  + 关键: 论证全程只用 $p$ 为下降方向 + 凸性, 不需要 $p=-\nabla f$, 所以 Armijo 是关于"沿下降方向走多远"的步长准则, 不绑定梯度下降

### 2.  Asg2 P1(d)
+ Question: $f$ 有下界且 $L$-光滑, GD 每步取某个 $\alpha_k>0$ 使 Armijo 成立 (同一 $c_A$), 是否必有 $\|\nabla f(x_k)\|\to 0$.
+ good idea:
  + 下降方向上充分小的正步长总过 Armijo; 缺步长一致下界时, 可人为取 $\alpha_k\sim 1/(k+1)^2$
  + 反例取 $f(t)=\frac12 t^2$: $t_{k+1}=t_k(1-\alpha_k)$, 而 $\sum\alpha_k<\infty$ 时无穷乘积 $\prod(1-\alpha_k)$ 收敛到严格正极限, 故 $t_k\not\to 0$, 梯度不趋于 $0$
  + 对照: 课堂回溯从固定 $\bar\alpha$ 起缩才给出 $\alpha_k$ 的正下界, 那才足以推 $\|\nabla f\|\to 0$

### 3.  TUT04 P1(e)
+ Question: 满步牛顿, Hessian $\rho$-Lipschitz, $\mu$-强凸; 证 $\|x_k+p_k-x^\star\|\le\frac{\rho}{2\mu}\|x_k-x^\star\|^2$.
+ good idea:
  + 记 $e=x-x^\star$, 目标范数是 $\|e+p\|$ (不是单独拆 $\|p\|$ 与 $\|e\|$)
  + 用 $p=-H(x)^{-1}g$ 提出逆: $e+p=H(x)^{-1}(H(x)e-g)$, 把差收到括号里
  + FTC: $g=\int_0^1 H(x^\star+te)e\,dt$, 故 $H(x)e-g=\int_0^1[H(x)-H(x^\star+te)]e\,dt$
  + 再用 $\|H^{-1}\|\le 1/\mu$ 与 $\|H(x)-H(x^\star+te)\|\le\rho(1-t)\|e\|$, 积分得 $\frac{\rho}{2\mu}\|e\|^2$
