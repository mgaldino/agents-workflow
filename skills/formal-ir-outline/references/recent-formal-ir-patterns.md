# Recent Formal IR Pattern Map

This reference summarizes recurring structure in recent formal/theory-oriented papers in IR, IPE, security, and conflict journals, roughly 2021-2026. It is a practical pattern map, not a complete bibliometric census.

Use this file to answer questions such as:
- Should a proposition, lemma, proof, or example go in the body or appendix?
- Do recent IR journals expect game trees or timing diagrams?
- How much verbal intuition usually surrounds formal results?
- What kinds of figures, numerical examples, extensions, and appendices are standard?

## Papers Sampled

Recent examples used to calibrate the rules:

- "Foreign Policy Appointments," *International Organization*, Cambridge Core: https://www.cambridge.org/core/journals/international-organization/article/foreign-policy-appointments/405EA13E4CEE2F0D6059BBB686C3D54B
- "Penalizing Atrocities," *International Organization*, Cambridge Core: https://www.cambridge.org/core/journals/international-organization/article/penalizing-atrocities/B536E23AD0979B20AAAC9D827B5903A5
- "Alliance Formation in Regional Space: Modeling the Strategic Interaction of Geography and Coalition Formation," *Journal of Conflict Resolution*, SAGE: https://journals.sagepub.com/doi/full/10.1177/00220027251341793
- "The Shadow of Deterrence: Why Capable Actors Engage in Contests They are Destined to Lose," *Journal of Conflict Resolution*, SAGE: https://journals.sagepub.com/doi/pdf/10.1177/00220027231166345
- "Economic Origins of Border Fortifications," *Journal of Peace Research*, Oxford Academic: https://academic.oup.com/jpr/article/62/1/104/7951858
- "Why Do Rising Powers Engage in Games of Influence? Proxy Competition and Regime Vulnerability," *Journal of Peace Research*, Oxford Academic: https://academic.oup.com/jpr/article/62/3/485/8159505
- "Who Should Fight? The Global Organization of Civil Conflict," *International Studies Quarterly*, Oxford Academic: https://academic.oup.com/isq/article/67/3/sqad057/7240571
- "Weak Sovereignty and Interstate War: A Contractual Theory of Intervention," *International Theory*, Cambridge Core: https://www.cambridge.org/core/journals/international-theory/article/weak-sovereignty-and-interstate-war-a-contractual-theory-of-intervention/5C2E93C864E4016064BB4AA5E39F67B0
- "Less Is More: Agency Independence and the Elusiveness of Democratic Standards," *Review of International Organizations*, Springer: https://link.springer.com/article/10.1007/s11558-024-09543-0

## Main Observed Pattern

Recent formal IR papers generally put the substantive formal content in the main text and the mathematical verification in the appendix.

The main body usually contains:
- Puzzle and political mechanism in prose.
- Model primitives: players, actions, information, preferences/payoffs, timing, solution concept.
- A timing diagram, game tree, or model figure when the strategic sequence is not obvious.
- Main propositions and the comparative statics that carry the contribution.
- Verbal intuition after each central result.
- Substantive implications, examples, empirical predictions, or case logic.

The appendix usually contains:
- Full proofs of propositions.
- Lemmas used only inside proofs.
- Long case analyses and algebraic derivations.
- Existence/uniqueness results and technical boundary conditions.
- Extensions and robustness analyses that preserve the main logic.
- Simulation/numerical details when figures are based on parameter choices.

## Propositions in the Body

Body propositions are used as the paper's public-facing mathematical takeaways. They should be in the main text if a reader must know the result to understand the argument.

Typical body-worthy propositions:
- Equilibrium characterization.
- Main comparative static.
- Main mechanism or paradox.
- Substantive implication stated as a formal result.
- Result that separates the paper from the literature.

Best practice:
- Introduce the proposition with a short paragraph explaining what question it answers.
- State the proposition compactly.
- Immediately follow with intuition in plain language.
- Refer to the appendix for the proof unless the proof itself is central to the mechanism.

## Lemmas

Lemmas are uncommon as main-text objects in IR outlets unless they are conceptually meaningful. A lemma belongs in the body only when it is a named building block for the reader's understanding.

Put a lemma in the body if:
- It establishes a threshold, incentive constraint, or belief logic that is itself substantively interpretable.
- Later propositions are unintelligible without it.
- It can be stated and explained in plain English.

Move a lemma to the appendix if:
- It exists only to simplify a proof.
- It is a case split, sign check, algebraic inequality, or continuity argument.
- It does not change the political interpretation.

If a lemma is technical but important, summarize it in prose in the body: "The first step is to show that the challenger attacks only when the expected concession value exceeds the escalation cost; Lemma A.1 formalizes this threshold."

## Proof Placement

The dominant IR convention is proof-in-appendix. This is stronger in general IR and field journals than in pure theory journals.

Keep full proofs in the body only when all of the following hold:
- The proof is short, usually less than a page.
- The proof reveals the mechanism better than prose alone.
- The proof uses a clean argument rather than long algebra.
- The reader would misunderstand the result without seeing the argument.

Use a body proof sketch when:
- The proof is long but the strategic logic is important.
- Backward induction has a key step that carries the interpretation.
- The main result follows from one non-obvious incentive comparison.

Move proofs to the appendix when:
- They are algebraic, repetitive, case-heavy, or derivative-based.
- They verify existence, uniqueness, or boundary conditions.
- They generalize a simpler result already explained in the body.
- They are needed for rigor but not for narrative comprehension.

## Game Trees, Timelines, and Figures

Extensive-form papers usually need a visual representation in the main text. The figure does not have to be the full tree if the full tree is too large.

Use:
- **Game tree** when choices, information sets, or sequential moves are the main point.
- **Timing diagram** when the sequence matters but the full branching structure is visually unwieldy.
- **Parameter-region figure** when equilibrium cases depend on thresholds.
- **Comparative static plot** when a result is clearer as a monotone or non-monotone relation.
- **Conceptual figure** when the model has spatial, network, or coalition structure.

For complicated games, put a simplified figure in the body and the full derivation or complete tree in the appendix.

## Verbal Intuition

Recent formal IR papers rely heavily on prose because their readers are usually substantively trained IR scholars, not only theorists.

Use this rhythm:

1. Before the result: one paragraph says what the result will resolve.
2. Formal result: proposition/corollary/theorem.
3. After the result: one to three paragraphs explain the mechanism.
4. Then: implications, cases, or comparison to existing theory.

An intuition paragraph should identify:
- The binding incentive or constraint.
- The belief or information logic, if any.
- Why a parameter increase strengthens or weakens the mechanism.
- The political meaning of technical terms.
- Why the result is surprising or useful.

Avoid "as the proof shows" prose. Explain the causal logic in substantive language.

## Numerical Examples and Illustrations

Numerical examples are useful but should be clearly marked as illustrative. They should not be the only reason a result seems plausible.

Use examples when:
- The equilibrium has several cases.
- A threshold result is hard to parse from notation.
- The model produces a non-monotonic result.
- A simple parameterization helps the reader see the mechanism.

Place in the body:
- One compact example that teaches the mechanism.
- A figure generated from simple parameters if it clarifies the result.

Place in appendix:
- Alternative parameterizations.
- Simulation code or computational details.
- Repetitive robustness plots.

## Extensions

Recent formal IR papers commonly include extensions, but the body usually presents only those that change interpretation or defend the model against obvious objections.

Body extensions should answer a reviewer-like question:
- What if information is noisy?
- What if the actor has outside options?
- What if commitment is partial?
- What if there are more actors?
- What if the cost structure is asymmetric?

Appendix extensions are appropriate when:
- The result is unchanged.
- The extension is mainly technical.
- It duplicates the logic of the baseline model.
- It would interrupt the main narrative.

## Outline Templates

### Pure Theory IR Paper

1. Introduction
2. Puzzle, Existing Logic, and Strategic Tension
3. Baseline Model
4. Equilibrium Analysis
5. Comparative Statics and Substantive Implications
6. Extensions / Scope Conditions
7. Conclusion
8. Appendix A: Proofs
9. Appendix B: Additional Results
10. Appendix C: Extensions

### Theory + Empirical Implications Paper

1. Introduction
2. Substantive Problem and Literature
3. Model
4. Formal Results
5. Observable Implications
6. Evidence / Case Illustrations / Empirical Test
7. Alternative Explanations and Scope Conditions
8. Conclusion
9. Appendix A: Proofs
10. Appendix B: Data, Cases, or Additional Analyses
11. Appendix C: Extensions

### Complex Extensive-Form Game Paper

1. Introduction
2. Strategic Setting and Motivating Example
3. Game Form and Timing
4. Equilibrium Concept and Baseline Analysis
5. Main Results
6. Intuition via Simplified Example or Figure
7. Extensions
8. Conclusion
9. Appendix A: Full Equilibrium Characterization
10. Appendix B: Proofs
11. Appendix C: Alternative Timing / Information Structures

## Red Flags

Flag these when suggesting an outline:

- The model section is longer than the analysis section.
- The paper has many propositions but no hierarchy among them.
- Lemmas in the body are purely algebraic.
- Results appear before the reader knows the political question they answer.
- Proofs consume pages of main text without adding intuition.
- The appendix does not mirror the main paper's result numbering.
- Figures show decorative complexity rather than simplifying the game.
- Examples introduce arbitrary assumptions and then get interpreted as general.
- The paper has multiple models but no clear baseline.

## Recommended Editorial Default

For most formal IR papers:

- Main body: one baseline model, one clear model figure, 2-4 main propositions, key comparative statics, one or two mechanism figures/examples, and strong prose intuition.
- Appendix: all full proofs, most lemmas, all lengthy algebra, robustness, extensions, numerical details, and generalized versions.

The goal is that a competent IR reader can understand the contribution in 30 minutes, while a skeptical theorist can verify the mathematics in the appendix.
