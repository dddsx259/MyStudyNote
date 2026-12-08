# -*- coding: utf-8 -*-
"""Build dddsx 第四版.docx by replacing only body-text runs in dddsx 第三版.docx.
Preserves the 3 inline figures, 3 Caption paragraphs, styles, footer and references.
"""
import copy
import re
import shutil
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

BASE = Path("/Users/dddsx259/work/My Study Notes/HKU CCST5037 Mathematics A Cultural Heritage/Assignment/GP/essay")
SRC = BASE / "dddsx 第三版.docx"
DST = BASE / "dddsx 第四版.docx"

BODY = {
    4: """Sixteen tiles can show why odd numbers add up to a square. Place one tile in a corner, then wrap three around it to make a two-by-two square. Repeat the process. Each time the side length increases by one, the number of tiles added is the next odd number. Figure 1 makes it easy to see why the sum of the first four odd numbers equals 4².""",

    6: """Colour the same sixteen tiles like a chessboard and the square looks just as orderly. The alternating colours show which tiles touch which. The L-shaped borders show when each tile arrived. On the four-by-four square the last border is seven tiles, three along the top, three down the side, and the corner counted once. The next border takes nine, four along each arm plus the shared corner. A chessboard cannot tell you either number. For a question about odd numbers, the borders are the arrangement that answers it.""",

    7: """An elegant presentation can help someone understand an argument. It cannot by itself settle the argument's mathematical value. Elegant presentation here means an economical, well-organised account: the steps are arranged so that the next one is easy to see. The test is whether a student can produce the next case. Show the four-by-four square and ask for the next border; a student who answers nine and can say why has understood something the tidy picture alone does not give. A teacher choosing a proof for a lesson has to ask both questions: does this presentation help, and does the proof establish something worth understanding? Hardy's A Mathematician's Apology (1940) and Gian-Carlo Rota's "The Phenomenology of Mathematical Beauty" (1997) answer the second question differently.""",

    9: """In A Mathematician's Apology, Hardy writes that "Beauty is the first test" (1940, §10). Euclid's proof about primes shows what that test can mean. Suppose someone claims to have listed every prime. Multiply the listed primes and add one. Each listed prime divides the product exactly, so dividing the new number by any of them leaves a remainder of one. Every integer greater than one has a prime divisor. So at least one prime has escaped the list. The new number need not be prime itself. Take the list 2, 3, 5, 7, 11, 13: the product plus one is 30,031, and 30,031 = 59 × 509. Both factors lie outside the list.""",

    10: """Hardy finds "unexpectedness," "inevitability" and "economy" in such arguments (1940, §18). At first there seems little reason to add one. Once the remainder is in view, no simpler move suggests itself: the same addition defeats every prime on the list, however long the list grows. Economy in the reasoning is not the same as brevity on the page. An editor could shorten the paragraph by cutting the sentence about remainders, but then the 30,031 example loses its point. Without that sentence, 59 and 509 look like lucky factors; with it, they are the factors the proof guarantees lie outside the list. The sentence adds no new arithmetic. It tells a beginner why the arithmetic had to work.""",

    11: """Rota separates the elegance of a lecture from the beauty of the proof it presents. He singles out Hermann Weyl's proof of the equidistribution theorem as a beautiful proof that can be delivered with different degrees of elegance (1997, pp. 177–178). Consider two lectures on the same material. The first introduces every symbol at the outset; the second introduces each symbol when it first does work. A listener will probably follow the second more easily. Both lecturers prove the same result by the same route. The difference is visible in a small thing: the second writes "for every epsilon > 0" before "there exists delta > 0", and the order of the sentence matches the order of the argument.""",

    12: """Rota imagines a mathematician who has checked an argument and still asks, "What is this good for?" (1997, p. 181). An answer can point to an earlier result the theorem explains. Weyl's theorem is one: it says that the multiples of an irrational number are spread evenly through every subinterval of the unit interval, and its proof connects a statement about a sequence to a statement about averages. Rota calls this gain in understanding enlightenment: seeing why a result is true and what it connects to, rather than only confirming that it is true. He also observes how readily an experienced mathematician remembers the moment of insight while forgetting the work that made it possible (1997, pp. 179–180). The lecturer who remembers only that moment may not see what the student still lacks. A second example, or an extra line of calculation, can supply the missing connection; cutting it makes the lecture shorter and the argument harder to enter.""",

    13: """Rota challenges Hardy's emphasis on surprise. A result can surprise a mathematician who finds little beauty in it (1997, p. 172). Hardy himself grants surprise and ingenuity to chess problems (1940, §11). A chess problem can astonish a solver and still be a puzzle, not a theorem. What separates Euclid's proof from the puzzle is what else depends on the primes: every integer has a unique prime factorisation, and that fact supports results far beyond the proof itself (1940, §§14, 18). The surprise of adding one is worth noticing, but it is not the whole achievement. The proof also shows that no finite list can be complete, and it does so without naming a single prime. That is the part a student can use.""",

    15: """Here are two pairs of methods. For π, one route traps the value between the perimeters of inscribed and circumscribed polygons; the other computes it from a series whose first term already gives six decimal places. For the infinitude of the primes, one route uses Euclid's remainder; the other uses Euler's product and the divergence of the harmonic series. Each pair reaches the same result by routes that make different things visible. The polygon route shows where the uncertainty comes from and how to shrink it; the series route gives digits quickly but hides the algebra that produces them. The same split appears in the prime proofs: Euclid's route shows why one move is enough, while Euler's route opens a connection to analysis.""",

    17: """Archimedes trapped π between two polygons. An inscribed polygon has a perimeter shorter than the circumference; a circumscribed one has a perimeter longer. If the circle has radius r, dividing those perimeters by 2r turns them into lower and upper bounds for π. Doubling the number of sides pulls the bounds together. With 96 sides, Archimedes established that π lies between 3 + 10/71 and 3 + 1/7 (Archimedes, 1897, Proposition 3). Those bounds are 3.1408 and 3.1429, with π = 3.14159... between them. More than two thousand years ago in Greece, and later in China, mathematicians used the same construction (Figure 2, left panel). Liu Hui used inscribed polygons in the third century; later accounts credit Zu Chongzhi, in the fifth century, with bounds that give π to seven decimal places.""",

    18: """Ramanujan's 1914 series for 1/π (Figure 2, right panel) begins with 2√2 × 1103 / 9801. That first term gives 1/π = 0.318309878...; its reciprocal, 3.14159273..., is π correct to six decimal places. Each additional term adds roughly eight more digits. The constants 9801, 26390 and 1103 look arbitrary until the series is connected to modular equations and elliptic functions. You can check the digits without knowing why the terms fall where they do. The polygon bounds show why the interval closes in; Ramanujan's series shows nothing of the kind until the derivation is followed. Seeing where the eight digits per term come from takes a good grounding in the relevant algebra. The digits are easy to check; the derivation is where the constants begin to make sense.""",

    19: """Euclid's argument settles the question with one construction. Suppose the primes are p_1 through p_n, and let N be their product plus one. No prime on the list divides N, so N has a prime divisor outside the list. The proof never names that prime. It does not need to. Whether N is prime or composite, some prime escapes the list, and the same move works for any finite list. Hardy judges the proof to be of the first rank for unexpectedness, inevitability, and economy (1940, §§12, 18). One operation is enough. Where the missing prime lies, and how the primes are distributed, are questions the proof leaves untouched; divisibility alone settles the one it asks.""",

    20: """Euler's proof of the same theorem makes a connection that Euclid does not need. It starts with the harmonic series 1 + 1/2 + 1/3 + 1/4 + …. Because every positive integer has a unique prime factorisation, the product of 1/(1 - 1/p) over all primes p produces every reciprocal exactly once (Euler, 1744). If there were only finitely many primes, that product would have finitely many factors, each with a finite sum, so the product would be finite. The harmonic series is not finite: its first ten terms sum to about 2.93, its first hundred to about 5.19, and the partial sums keep growing. A finite product cannot equal a series with no upper bound. The divergence of the harmonic series therefore tells us something about the supply of primes. The modern reconstruction is not Euler's original argument in every detail: his 1744 treatment of divergent series is not rigorous by present standards.""",

    22: """The polygon bounds hand you the next step: double the sides and the interval shrinks. Euclid's remainder does the same for his proof: divide N by any listed prime, get remainder one, and any prime factor of N must lie outside the list. Ramanujan's series and Euler's product do not hand you the next step. Ramanujan's derivation links the digits to modular equations; Euler's product links the primes to the harmonic series. Those links are the reason the longer routes are worth following.""",

    24: """Euclid's proof asks you to hold one thing in mind: the remainder is one. Euler's proof asks you to hold the product over primes alongside the harmonic series, and to see how the first becomes the second. The shortest route rarely reveals the most. It does ask least of working memory.""",

    25: """One quantifier states that "for all even numbers, their square is even." A second example adds an alternation: "for any number N, there exists a prime greater than N." The idea of counting such alternations comes from the arithmetical hierarchy (Kleene, 1943). The epsilon-delta definition of a limit adds another: for all epsilon greater than zero, there exists a delta greater than zero, such that for all x satisfying a distance condition, the function value lies within epsilon of the limit. A student can follow each clause and still lose the order. Take f(x) = x² at x = 2, with epsilon = 0.1. The choice delta = 0.01 works: every x within 0.01 of 2 has x² within 0.0401 of 4. The same delta has to work for every such x. A student who chooses a new delta for each x has reversed the order the definition requires.""",

    26: """In the lecture on Weyl's proof, a symbol introduced where it first does work gives students one less thing to remember. Write "for every epsilon > 0" before "there exists delta > 0" and the order of the line matches the order of the definition. Write them the other way and the statement changes. A short explanation of the main idea before the technical details can give students something to look for as they work through the proof. Euclid's proof benefits from an extra sentence in the same way. Saying that the same remainder occurs for every listed prime lets students see why Hardy admired the economy of adding one.""",

    27: """In November 2026, two claims of a proof of the Riemann hypothesis emerged. Levent Alpöge, a mathematician at Anthropic, said he had discovered a proof working with Claude; a separate, human-written preprint by Alessandro Maria Masullo also claimed a proof (Nature, 2026). Neither claim had been verified when first reported. Nature described Alpöge's document as a sketch and reported that mathematicians considered it difficult to digest; Masullo's paper was undergoing major revision (Nature, 2026). The documents alone did not settle the question. Mathematicians reading Alpöge's sketch still had to work out how its steps fit together, and a sketch is not a proof until those steps are checked. The episode also shows where AI can help: searching across fields and carrying out long symbolic derivations. It does not remove the checking.""",

    28: """Expanding the argument into prose that a person could read would take more than 250,000 pages, while the Lean formalisation he released runs to about 17 million lines of code in 175,187 files (Alpöge, 2026), covering both the Riemann hypothesis and its generalisation to Dirichlet L-functions (Rubinstein, 2026). Even if every mathematician from the beginning of the subject to the present spent a lifetime reading it, they might not finish. Yu Deng, a 2026 Fields Medalist, said 250,000 pages could not possibly be readable and that he would wait for a readable version (Red Star News, 2026). A circulating WeChat screenshot attributed to him was blunter: he would not look until a version of 500 pages or less existed (Zhihu user, 2026). Yet after independent checks by dozens of members of the Lean community, the proof is very likely correct (Lean FRO & Mathlib Initiative, 2026; Scientific American, 2026). This is a vivid demonstration of AI's capacity to handle long, complicated information. At the same time, a proof that humans cannot understand forces us to ask whether the value of mathematics is, to some extent, determined by our capacity to understand it.""",

    29: """Even with the formal checks complete, the announcements leave mathematicians with work of the kind Rota described. A checker can confirm that each of the 17 million lines follows from the one before. It cannot say which line was the idea. Nor can it say whether that idea will help with another problem. Checking a long derivation and saying what its central idea achieves are different tasks, and only the first has been automated.""",

    31: """Ask a student to draw the next border around the four-by-four square. The border takes four tiles along each of two sides and one more at the corner: nine in all. If the student can say why the corner is counted once, the teacher can tell that the shape of the border has done some of the explaining. A student might prefer the symmetry of the chessboard colouring. That preference is reasonable, but the chessboard does not show where the nine comes from. For a lesson on odd numbers, the border is the arrangement that lets students work out how the square grows.""",

    32: """A referee reading a second proof of a known theorem can ask what the new argument gives us. Euclid's proof settles the infinitude of the primes with one construction. Euler's proof takes longer: it needs the product over primes and the divergence of the harmonic series. The longer proof earns its space if the connection it uncovers gives us a method for another problem. Euler's product did: it became one of the starting points of analytic number theory. If the second proof only repeats the first in more words, the referee has no reason to accept it.""",

    33: """Elegant presentation can make a proof easier to understand. It cannot by itself tell us what the proof is worth. A rough first proof may settle a question that has resisted other approaches; a beautiful proof may leave the next step hidden. The test is local: which step did the presentation make clear enough for someone else to use? For the square, the answer is the border that turns 4² into 5². A reader who can draw that border and say why it takes nine tiles has something to use. That is the judgement the essay has been arguing for.""",
}


def is_drawing_run(run):
    return bool(run._r.findall('.//' + qn('w:drawing')))


def replace_paragraph_text(p, text):
    text_runs = [r for r in p.runs if not is_drawing_run(r)]
    if text_runs:
        text_runs[0].text = text
        for r in text_runs[1:]:
            r.text = ""
    else:
        new_run = p.add_run(text)
        p._p.insert(0, new_run._r)


def main():
    if DST.exists():
        raise SystemExit(f"refusing to overwrite existing {DST}")
    shutil.copy2(SRC, DST)
    doc = Document(DST)

    expected = [4, 6, 7, 9, 10, 11, 12, 13, 15, 17, 18, 19, 20, 22, 24, 25, 26, 27, 28, 29, 31, 32, 33]
    assert len(doc.paragraphs) == 49, len(doc.paragraphs)
    assert len(doc.inline_shapes) == 3, len(doc.inline_shapes)
    assert set(BODY) == set(expected)

    for idx in expected:
        p = doc.paragraphs[idx]
        assert p.style.name == "Normal", (idx, p.style.name)
        replace_paragraph_text(p, BODY[idx])

    # Fix the one clear caption typo without touching the SEQ field.
    cap = doc.paragraphs[16]
    assert cap.style.name == "Caption"
    for r in cap.runs:
        if "approxmating PI" in r.text:
            r.text = r.text.replace("approxmating PI", "approximating π")

    doc.save(DST)

    # Verify images and captions survived.
    doc2 = Document(DST)
    assert len(doc2.paragraphs) == 49
    assert len(doc2.inline_shapes) == 3
    for i in (4, 15, 20):
        assert any(is_drawing_run(r) for r in doc2.paragraphs[i].runs), i
    captions = [p.text for p in doc2.paragraphs if p.style.name == "Caption"]
    assert len(captions) == 3, captions

    # Plain text: title/subtitle/course + headings/body + References; skip captions and empty.
    out = []
    for i, p in enumerate(doc2.paragraphs):
        t = p.text.strip()
        if not t:
            continue
        if p.style.name == "Caption":
            continue
        if i >= 34:  # References heading and entries
            out.append(t)
        elif p.style.name in ("Title", "Subtitle") or i == 2 or p.style.name == "Heading 1":
            out.append(t)
        elif p.style.name == "Normal":
            out.append(t)
    (BASE / "dddsx 第四版 纯英文.txt").write_text("\n".join(out) + "\n", encoding="utf-8")

    # Metrics on the 23 body paragraphs only.
    body = [doc2.paragraphs[i].text.strip() for i in expected]
    text = "\n".join(body)
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", text)
    sents = [s.strip() for s in re.split(r'(?<=[.!?"])\s+', text) if s.strip()]
    lens = [len(s.split()) for s in sents]
    import statistics
    print("paragraphs", len(body), "words", len(words), "sentences", len(sents))
    print("sentence mean", round(statistics.mean(lens), 1), "sd", round(statistics.pstdev(lens), 1))
    print("reader/readers", len(re.findall(r"\breaders?\b", text, re.I)))
    print("negation markers", len(re.findall(r"\b(?:is|are|was|were|does|do|did|can|could|has|have|will|would)\s+not\b|\bcannot\b|\bneither\b|\bnor\b|\bnot\s+merely\b|\bnever\b", text, re.I)))
    print("captions", captions)
    print("body word counts", [len(p.split()) for p in body])


if __name__ == "__main__":
    main()
