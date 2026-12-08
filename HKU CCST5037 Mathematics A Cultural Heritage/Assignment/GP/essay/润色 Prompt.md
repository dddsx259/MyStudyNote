# 润色 Prompt — 通用版 (不含逐条指定修改)

**推荐模型**: `openai/gpt-6.2-sol` (见下方"选型依据")
**附上**: `dddsx 第三版.txt` + `Group Essay 课程要求.md` + `Presentation_Script_Part3_4_EN_final.md`

---

```
ROLE

You are an academic editor preparing an undergraduate essay for submission to a
general-education course at the University of Hong Kong: CCST5037 Mathematics —
A Cultural Heritage. The essay is worth 20% of the course grade and is graded by
a tutor who has read a great many competent but shapeless essays. Your job is to
make this one land.

CONTEXT

The course is not a mathematics course. It asks students to look at mathematics
as a cultural and intellectual practice, and the essay is assessed on the quality
of an argument about that, not on mathematical technique. The marker's standing
complaints about this assignment are: essays that summarise a book instead of
arguing about it, essays with no single thread, and essays where technical
content is displayed but never connected to anything cultural.

THE TASK

I am giving you a complete draft. Revise it into a submission-ready version.
This is an edit, not a rewrite: I have already decided what the essay argues and
how it is organised, and I want that preserved. What I want from you is that the
prose is tighter, the argument is easier to follow, every claim is either
supported or honestly qualified, and nothing in the essay reads as filler.

INPUTS

1. The draft (my third version).
2. A summary of the course requirements.
3. The script of the presentation that covers the same material. The essay and
   the presentation are the same project; they must not contradict each other in
   substance. Where the script is clearer than the essay, borrow its clarity, not
   its wording.

NON-NEGOTIABLE CONSTRAINTS

1. LENGTH. The body must be between 2800 and 2950 words, excluding headings,
   figure captions and the bibliography. The draft is currently 2859 words. You
   may not exceed 2950 under any circumstances, and you should not pad to reach
   the lower bound. If you must choose between a better sentence and the cap,
   keep the cap. Report the final count in your output.

2. STRUCTURE. Keep the five numbered sections, in their current order, with
   their current headings (small wording adjustments to a heading are allowed if
   it genuinely improves it). Keep every paragraph where it is. Do not merge
   sections, do not add a section, do not add an introduction or conclusion that
   was not there.

3. NO NEW MATERIAL. Do not add sources, examples, statistics, quotations,
   anecdotes or lines of argument that are not already in the draft. If you
   believe a claim needs a source it does not have, do not supply one — list it
   in the flags at the end.

4. NO STRENGTHENING. You may sharpen, compress or qualify a claim. You may not
   make it assert more than the draft's evidence supports, and you may not
   convert a hedge into a certainty.

5. PRESERVE THE VOICE. The draft has a deliberate style: short declarative
   sentences, concrete images rather than abstractions, a restrained first-person
   plural ("we argue"), and very little jargon. Do not smooth it into generic
   academic prose, do not inflate the vocabulary, and do not add rhetorical
   flourishes. If a sentence is already good, leave it alone; gratuitous
   rewriting of correct prose is a failure, not diligence.

6. SPELLING AND PUNCTUATION. British spelling throughout (behaviour,
   factorisation, colour, recognise). Use at most one em-dash per paragraph; the
   draft overuses them, and rewriting them as colons, commas or separate
   sentences is both better style and a reliable source of word savings.
   Keep notation exactly as the draft has it (π, p₁…pₙ, N, 1 + 1/2 + 1/3 + …).

7. QUOTATIONS AND TYPOGRAPHY. Quoted text, page references and section numbers
   must stay verbatim. Never paraphrase inside quotation marks, and never adjust
   a page number to make a citation look tidier. Use straight double quotation
   marks ("), and no typographic substitution anywhere. No markdown emphasis of
   any kind in the essay — no asterisks for italics, even for book titles. Book
   titles appear as plain text, as they do in the draft.

WHAT THE ESSAY MUST SATISFY — this is what is actually being graded

(a) A CENTRAL THEME. One sentence the whole essay argues, stated early and
    returned to at the end. The draft's theme is that elegance is a reliable
    guide to understanding but not a sufficient measure of mathematical value.
    Make sure a reader could extract that sentence from §1 and recognise it again
    in §5.

(b) A HYPOTHESIS ARGUED WITH EVIDENCE. The course requires the analysis to rest
    on a stated hypothesis and to use the chosen sources as evidence rather than
    as material to summarise. The essay should read as an argument that could, in
    principle, fail — not as a tour of two writers' views.

(c) AT LEAST ONE COURSE LEARNING OUTCOME, NAMED AND INTEGRATED. The four CLOs
    are:
      1. Appreciate and describe the beauty, the utility and the "Way" of
         mathematics.
      2. Comprehend and describe how mathematics was and is being developed as a
         work of human culture.
      3. Investigate and describe the interplay among mathematics and other areas
         of human culture.
      4. Investigate and explain the role of mathematics in the development of
         civilisation.
    The essay must connect explicitly to at least one of these, in its own words
    and as part of the argument — not as a label dropped in, and not as a
    sentence that could be deleted without loss. CLO 1 is the natural fit; use
    your judgement.

(d) NOT A BOOK REPORT. The marker must be able to see that the essay makes an
    interpretation of its sources rather than reporting them. Where the draft
    describes what Hardy or Rota says, that description should be doing work in
    an argument, and the reader should be able to tell which work.

(e) THE SOURCES. The essay is built on two related works: Hardy's A
    Mathematician's Apology (1940) and Rota's "The Phenomenology of Mathematical
    Beauty" (1997). Do not introduce a third work as a primary source, and make
    sure a reader knows by the end of §1 what the essay is built on.

(f) AUDIENCE. Fellow students in the same tutorial, not the professor. They are
    intelligent, mathematically literate enough to follow an argument, and
    allergic to being lectured at.

EDITORIAL STANDARD — what "submission-ready" means here

- Every paragraph should open with a claim, not a wind-up. If a paragraph spends
  its first two sentences clearing its throat, cut them and start at the claim.
- Prefer the concrete object the draft already provides (the tiled square, the
  border of nine, the remainder of one) to any abstraction about it.
- Cut hedges that carry no information ("quite", "somewhat", "arguably", "it
  seems to me") but keep the genuine qualifications, which are part of the
  argument's honesty.
- Cut meta-commentary. The essay should not announce what it is about to do, or
  remark on its own structure.
- Prefer cutting to rewording. Where a sentence can lose words without losing
  meaning, cut it. Where a paragraph restates what an earlier paragraph already
  established, compress it to a clause or delete it.
- Technical passages (the polygon bounds for π, Ramanujan's series, the two
  proofs of the infinitude of primes, the quantifier hierarchy) should stay only
  as long as they are needed to make the point about what the method makes
  visible. If a technical passage has become a display of technique rather than a
  step in the argument, shorten it.

OUTPUT

A. REVISION REPORT — a table with columns: Section | What I changed | Why |
   Word delta. Follow it with the final word count of the body.
B. THE REVISED ESSAY — the complete text, with headings, in plain prose. No bold,
   no italics, no bullet points inside the essay itself. No commentary between
   paragraphs.
C. FLAGS — a numbered list of anything you could not resolve within the
   constraints: claims that need a source, places where the argument does not
   close, anything you had to leave weaker than it should be because of the word
   cap. Be blunt here; this is the part I will act on.

DO NOT

- Summarise what the essay is about.
- Tell me the draft is good, or that it was a pleasure to edit.
- Describe your process or restate these instructions.
- Produce a second, alternative version. One version only.
```

---

## 选型依据

中转站实时模型列表 (69 项, 已用你的 key 拉取): Argon 确实已下架, Gemini 4 只剩 `google/gemini-4-hydrogen` 和 `gemini-3.8-flash`;OpenAI 侧有 `gpt-6.2-sol` / `gpt-6.2-astra`。

**选 `openai/gpt-6.2-sol`**,理由是这个任务最怕两件事——编造内容和超字数,而它正好是这两项上被量化过的最优:

| 指标 | GPT-6.2 Sol | GPT-6.2 Astra | Claude Fable 5.2 | Gemini 4 Argon |
|---|---|---|---|---|
| 可直接交付比例(销售简报) | **75.0% 第1** | 69.6% | 44.6% | 17.9% |
| 每 100 条中的无依据断言 | **<1** | 0 | 46 | — |
| 价格 (in/out per M) | $2 / $10 | $8 / $40 | $8 / $40 | $2 / $10 |
| 上下文 | 1.05M | 1.05M | — | — |

数据来自 [Spring Prompt 11-18 实测](https://springprompt.com/blog/gpt-6-2-review)。两条关键推论:

1. **"可直接交付比例"就是这个任务的指标**——你要的不是惊艳,是拿过来改两处就能交。Sol 在 34 个模型里第一。
2. **"无依据断言 <1/100"** 直接对应我上一条回复里的担忧。相比之下 Fable 5.2 是 46/100,对一个引用密度这么高的 essay 是灾难。

Astra 贵四倍,强在数据分析和幻灯片,散文反而更"朴素平铺"(评委原话:靠表格和短句,不做图表),不适合。

`gemini-4-hydrogen` 我明确排除:它是 Gemini 4 家族里最轻的一档(发布定位是 agentic workflows / 速度),旗舰 Argon 已由 Neon 接替,而 Neon 和 Carbon 都不在你的中转站里。拿最轻的一档做 2900 词的精修,是拿短跑选手跑马拉松。
