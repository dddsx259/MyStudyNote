# CCST5037 GP Presentation Script: Part 3 & Part 4

## Part 3: Verification and Explanation (Slides 11–18)

### Slide 11

Hi everyone, I'm Tim. Let me walk you through some mathematical examples to ground our argument. **<span style="color:red">(Press)</span>**

---

### Slide 12

We first consider a centuries-old problem: approximating **pi**, a key constant throughout the history of mathematics. **<span style="color:red">(Press)</span>**

---

### Slide 13

Thousands of years ago, **<span style="color:red">(Press)</span>** Zu Chongzhi in China and **<span style="color:red">(Press)</span>** Archimedes in Greece both noticed that **<span style="color:red">(Press)</span>** as a polygon's sides increase, its shape approaches a circle. **<span style="color:red">(Press)</span>** They used an inscribed and a circumscribed polygon to trap the circle's area from below and above **<span style="color:red">(Press)</span>** which gives upper and lower bounds for **pi**. This method of exhaustion vividly displays the geometric relation between polygons and the circle in the limit — tedious to compute, but beautifully elegant. **<span style="color:red">(Press)</span>**

---

### Slide 14

In more recent times, **<span style="color:red">(Press)</span>** Ramanujan discovered **<span style="color:red">(Press)</span>** seventeen infinite series, that each converge to **pi** with extraordinary efficiency. These are not random inspiration but the fruit of deep research in analytical number theory. The most famous, and the one that baffles outsiders, is this equation. **<span style="color:red">(Press)</span>** It contains numbers that look arbitrary and strange like 9801, 1103. Studied carefully, they're roots of certain modular equations. Colloquially "lacking elegance" — yet that doesn't diminish the profound mathematics within it. **<span style="color:red">(Press)</span>**

---

### Slide 15

Consider another problem: are there infinitely many primes? Primes have wide-ranging uses, but their distribution is irregular — so people naturally asked whether the supply is infinite. **<span style="color:red">(Press)</span>**

---

### Slide 16

**<span style="color:red">(Press)</span>** Euclid gave a remarkably elegant proof by **<span style="color:red">(Press)</span>** contradiction. Assume only finitely many primes exist, we can **<span style="color:red">(Press)</span>** construct a new prime, which is a contradiction to the assumption. When I studied olympiad maths in primary school, this proof appeared in almost every number theory textbook, which shows how elegant and simple it is. **<span style="color:red">(Press)</span>**

---

### Slide 17

**<span style="color:red">(Press)</span>** Euler used the **<span style="color:red">(Press)</span>** Euler product not only prove that primes are infinite, but also give some property of their distribution. **<span style="color:red">(Press)</span>** Through this proof Euler first linked number theory with analysis, giving rise to analytical number theory. The derivation is cumbersome and needs substantial background — profound, but not conventionally elegant. **<span style="color:red">(Press)</span>**

---

### Slide 18

Connecting back to our argument: these two examples show that elegant, concise forms help understanding, but many forms carry profound essence, yet look neither beautiful nor concise. Elegance of presentation and depth of content are distinct qualities — a proof can do well at one while limited in the other. **<span style="color:red">(Press)</span>**

---

## Part 4: Why Humans Crave Elegance — Arithmetical Hierarchy & Cognitive Limits (Slides 19–24)

### Slide 19

Our next question: if elegance isn't a reliable indicator of depth, why do humans still crave it so strongly? We'll use the Arithmetical Hierarchy and Cognitive Limits to explain. **<span style="color:red">(Press)</span>**

---

### Slide 20

The Arithmetical Hierarchy **<span style="color:red">(Press)</span>**, introduced by Stephen Cole Kleene in nineteen forty-three, describes the logical complexity of a proposition. Roughly, it counts how many times the logical quantifiers **"for all"** and **"there exists"** alternate.

Layer one **<span style="color:red">(Press)</span>**, **Pi-zero-one**, is a single **"for all."** For example: "For all students in HKU, they are all excellent!" — easy to understand.

Layer two **<span style="color:red">(Press)</span>**, **Pi-zero-two**, is **"for all… there exists…":** "For all students in HKU, there exists someone who likes playing games." Still not hard, right?

Layer three **<span style="color:red">(Press)</span>**, **Pi-zero-three**, adds one more nesting: "For all students in HKU, there exists someone who likes playing games, and all of them use HK servers." A little more complex. **<span style="color:red">(Press)</span>**

---

### Slide 21

Here is another example, **<span style="color:red">(Press)</span>** from MATH twenty-two forty-one Introduction to Mathematical Analysis, which I'm taking this semester. The **epsilon-delta** definition of a limit **<span style="color:red">(Press)</span>** is Layer three. **<span style="color:red">(Press)</span>**

The full definition of Arithmetical Hierarchy is far more complex; we've only sketched enough to support the argument that follows. **<span style="color:red">(Press)</span>**

---

### Slide 22

Once logical nesting exceeds three layers **<span style="color:red">(Press)</span>** — like the **epsilon-delta** definition — it becomes very hard for people to handle. Our HKU gamer example was manageable only because it used informal shorthand; in an imprecise sense, that's also the essence of mathematical definitions. This is why humans pursue brevity and elegance: overly complex propositions are hard to think through, let alone understand.

But — it's not a problem for AI. **<span style="color:red">(Press)</span>** Honestly, right now I really do want to surrender to AI.

---

### Slide 23

For AI on mathematical problems, there are two engines. **<span style="color:red">(Press)</span>**
Engine A: **<span style="color:red">(Press)</span>** vast cross-disciplinary knowledge — modern LLMs train on data a human couldn't read in thousands of years, and can recall and apply knowledge across fields.
Engine B: **<span style="color:red">(Press)</span>** handling far more complex logic. A long chain of quantifier-stacked propositions is hard for humans to handle, but for a hundreds-of-billions-parameter LLM, it's just a matter of computing attention, just some matrix multiplications. **<span style="color:red">(Press)</span>**

This year, AI results have burst forth. **<span style="color:red">(Press)</span>** Take OpenAI's disproof of the Unit Distance Conjecture in June this year.
**<span style="color:red">(Press)</span>** On the knowledge side, AI imported algebraic number theory into a planar geometry problem.
**<span style="color:red">(Press)</span>** On the logic side, it sustained deep reasoning chains to establish what Bloom called "valid" and Gowers called a "milestone."

Then on October, OpenAI disproved the Exponential Time Hypothesis, or **E-T-H**. Three pillars of complexity analysis in Theoretical Computer Science — a field I'm fond of — have now essentially fallen to OpenAI and Anthropic. **<span style="color:red">(Press)</span>**

---

### Slide 24

Returning to our argument: humans pursue elegant, concise representations because we handle only less complex logic. But complex propositions can equally embody profound meaning — and AI's mathematical achievements demonstrate exactly that.

Next, Ryan will give a conclusion of our research. **<span style="color:red">(Press)</span>**

然后是你的part