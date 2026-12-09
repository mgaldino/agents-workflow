---
name: formal-ir-outline
description: "Suggest an outline and appendix architecture for formal game-theoretic IR/IPE/security/conflict papers, including where to place propositions, lemmas, proofs, game trees, intuition, examples, figures, extensions, and online appendices based on recent formal IR journal practice."
---

# Formal IR Outline

Use this skill when the user wants to design, revise, or diagnose the structure of a formal paper in International Relations, International Political Economy, security studies, or conflict research. The core task is not just section titles; it is deciding what belongs in the main text versus appendix, how to stage formal results, and how to make the model readable to IR audiences.

## Initial Clarification

If essential context is missing, ask only the minimum needed. Otherwise, proceed with explicit working assumptions rather than stopping.

Cover:
- Research question and intended contribution.
- Target audience or journal family: general IR, IPE, conflict/security, or mixed methods.
- Model class: extensive-form game, signaling/screening, bargaining, repeated game, contests, networks, voting, principal-agent, or other.
- Core strategic mechanism in one sentence.
- Number and type of formal results: propositions, corollaries, lemmas, comparative statics, examples.
- Whether the paper has empirical tests, case illustrations, simulations, or only theory.
- Long-run goal if it matters: journal submission, dissertation chapter, seminar paper, revise-and-resubmit, or grant/pitch.

After the first outline, include follow-up questions only if they are necessary for the next iteration.

## Reference Map

For detailed patterns from recent formal IR papers, read:

- `references/recent-formal-ir-patterns.md`

Use that file when the user asks for journal-based conventions, placement of proofs/lemmas, or examples from recent IR/IPE/conflict papers.

## Output Contract

Return a practical outline, not a generic essay. The default answer should contain:

1. **Working Assumptions**
2. **Structural Diagnosis**
3. **Recommended Paper Outline**
4. **Formal-Content Placement Plan**
5. **Appendix Architecture**
6. **Figures, Examples, and Intuition Plan**
7. **Risks and Tradeoffs**
8. **Open Decisions (if needed)**

When useful, include a page-budget table with section, purpose, main contents, formal objects, and what moves to the appendix.

## Default Structure for Formal IR Papers

Use this as the baseline unless the model or target outlet points elsewhere:

1. **Introduction**
   - Puzzle, substantive stakes, model in plain language, main result intuition, contribution.
   - Do not start with notation.
   - State the strategic mechanism before the formal model appears.

2. **Substantive Theory / Motivation**
   - Explain the political environment, actors, institutional facts, and why a formal model is needed.
   - Use a motivating case or stylized example if it clarifies the strategic tension.
   - Keep literature positioning concise; do not bury the model behind a long literature review.

3. **Model**
   - Present players, timing/actions, information, preferences/payoffs, solution concept.
   - For extensive-form games, include a main-text game tree or timing diagram unless the game is too large. If too large, include a simplified timing figure in the body and the full tree or detailed timing in the appendix.
   - Define only notation used repeatedly. Avoid introducing symbols for one-off prose claims.

4. **Analysis / Results**
   - Put the main propositions in the body.
   - Precede each result with one short setup paragraph.
   - Follow each result with intuition in plain language. For central results, use 1-3 paragraphs; for secondary results, one paragraph is often enough.
   - Use corollaries for direct comparative statics or observable implications when they are central to the argument.

5. **Extensions / Scope Conditions / Robustness**
   - Include only extensions that protect the main contribution or answer predictable reviewer concerns.
   - Move algebra-heavy or parallel extensions to the appendix; summarize the logic in the body.

6. **Empirical Implications / Illustration** (if applicable)
   - Translate formal results into observable implications, cases, simulations, or simple plots.
   - Do not let empirics obscure the theory if the intended contribution is formal.

7. **Conclusion**
   - Reconnect the formal mechanism to the original IR problem and state what the model changes about existing thinking.

## Placement Rules

### Propositions

Put a proposition in the main body when it is one of the paper's substantive takeaways, delivers a comparative static the paper will discuss, or defines the equilibrium logic readers must understand.

Move a result to the appendix when it is:
- A technical existence, uniqueness, continuity, or monotonicity claim needed only to support the main result.
- A parallel case result with the same logic as a main proposition.
- A generalized version of a simpler body result.
- A robustness result whose political message can be summarized in prose.

### Lemmas

Put a lemma in the main body only if it is a conceptual stepping stone the reader needs to understand the mechanism. It should have an intuitive label and be discussed in prose.

Move a lemma to the appendix when it is algebraic scaffolding, a proof device, a boundary-condition claim, or a case split that only mathematicizes the proof.

### Proofs

The default for IR journals is: formal statement in the body, proof in appendix.

Keep a proof or proof sketch in the body only when it is short, elegant, and mechanism-revealing. A main-text proof should teach the reader why the political logic works, not just verify algebra.

Move proofs to the appendix when they:
- Require long algebra, case analysis, backwards induction details, or derivative/sign checks.
- Establish existence/uniqueness without changing the substantive interpretation.
- Repeat proof logic already shown once.
- Are needed for rigor but not for a 30-minute reader to understand the argument.

If the proof is central but long, put a **Proof Sketch / Logic of the Result** paragraph in the body and the full proof in the appendix.

### Game Trees and Timing Figures

For extensive-form games, the main text should usually include a game tree, timing diagram, or flow chart. If the tree is visually unwieldy, show a simplified strategic sequence in the body and put the full tree, information sets, or payoff details in the appendix.

For signaling, screening, bargaining, or crisis games, a compact timing diagram often communicates better than a full tree. For contests or spatial models, use a parameter-region or best-response figure when it clarifies equilibrium selection.

### Verbal Intuition

Every central formal result needs verbal intuition. A good intuition paragraph should:
- Restate the result without notation.
- Identify the strategic force: incentive, constraint, belief update, commitment problem, selection effect, or distributional tradeoff.
- Explain why the result is non-obvious relative to existing expectations.
- Translate key parameter movements into political language.
- Connect the result to the empirical or substantive implication.

Do not make intuition a paraphrase of the proof. It should explain the mechanism, not narrate algebra.

### Numerical Examples and Figures

Use numerical examples when they make an equilibrium case, threshold, or comparative static easier to see. Keep them deliberately simple and analytically transparent.

Use figures when they show something prose cannot:
- Timing/game sequence.
- Equilibrium regions in parameter space.
- Comparative statics or thresholds.
- Payoff tradeoffs.
- A worked example of the mechanism.

Avoid numerical examples that introduce arbitrary functional forms without clarifying what is general and what is illustrative.

## Recommended Appendix Architecture

Use appendix sections that mirror the paper:

- **Appendix A. Proofs**
  - A.1 Proof of Proposition 1
  - A.2 Proof of Proposition 2
  - A.3 Proofs of Lemmas

- **Appendix B. Additional Results**
  - Technical lemmas, corollaries, boundary cases, generalized statements.

- **Appendix C. Extensions and Robustness**
  - Alternative timing, alternative information assumptions, additional actors, relaxed assumptions.

- **Appendix D. Numerical Examples / Simulations** (if used)
  - Parameter choices, computation details, reproducibility notes.

- **Appendix E. Empirical or Case Details** (if used)
  - Additional coding, case evidence, data details, supplementary tables.

In the body, cite appendix items precisely: "Appendix A.2 proves Proposition 2"; "Appendix C shows the result survives when the challenger observes the signal with noise."

## Page-Budget Heuristics

For a 35-45 page article manuscript:

| Section | Typical length | Formal load |
|---|---:|---|
| Introduction | 3-5 pages | No notation; verbal summary of main result |
| Motivation / Theory | 3-7 pages | Light notation only if indispensable |
| Model | 3-6 pages | Primitives, timing, solution concept, core assumptions |
| Analysis | 6-10 pages | Main propositions, intuition, key figures |
| Extensions / Implications | 4-8 pages | Corollaries, scope conditions, empirical implications |
| Conclusion | 1-2 pages | No new formal content |
| Appendix | As needed | Proofs, technical lemmas, derivations, robustness |

## Tone and Judgment

Be decisive and editorial. The user needs help making placement choices. Avoid saying "it depends" without giving a recommended default and the condition that would change it.

When giving advice, tie each recommendation to reader cognition: what a competent IR reader must understand in the body, and what can be verified later in the appendix.
