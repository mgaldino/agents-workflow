---
name: solve-dynamic-games
description: Resolver ou auditar jogos dinâmicos, verificando dependências entre subjogos, valores de continuação e ordem da solução.
---

# Solve Dynamic Games

## Objective

Prevent equilibrium proofs from using unresolved future behavior. First specify the extensive form and its payoff- and belief-sufficient states, then build the dependency graph, solve continuation problems from the end backward, and audit that the executed derivation followed that order.

This skill complements domain-modeling and proof-audit skills. It controls the dynamic dependency structure; it does not replace substantive modeling judgment or algebraic verification.

## Non-negotiable invariant

A decision problem may be solved only after every continuation problem reached by its feasible actions has a closed equilibrium object.

Treat a continuation as closed only when its strategies, beliefs where relevant, payoffs in native time units, equilibrium multiplicity or selection rule, assumptions, and provenance are explicit. Never let a predecessor agent rederive, repair, or choose among its own unresolved continuations.

Use a lightweight inline ledger for an elementary game solved by one agent in one turn. Require persistent manifests and content hashes whenever derivations are delegated, parallelized, reused across files or sessions, or audited from logs.

## Choose the recursion method

Classify the game before deriving anything:

- Finite horizon and acyclic continuation graph: use reverse topological order. Ordinary backward induction is the perfect-information special case.
- Finite imperfect information: recurse over continuation games and information sets under the requested solution concept. Do not call every continuation a proper subgame.
- Simultaneous moves within a stage: solve the local normal-form or Bayesian game at that state before exporting its continuation payoff.
- Infinite horizon, repeated states, or cycles: formulate a Bellman, fixed-point, value-iteration, policy-iteration, or recursive-equilibrium problem. Do not pretend that a last round exists.
- Multiple continuation equilibria: propagate an equilibrium correspondence or an explicit, primitive-supported selection rule. Do not silently replace a set with a scalar.

If the solution concept is unspecified and different concepts can change the answer, stop at Gate 0 and request a protocol decision.

## Workflow

### Gate 0 — Freeze the game contract

Before solving, write an extensive-form contract containing:

1. Players, types, Nature moves, and common prior.
2. Ordered histories or states and the player or simultaneous movers at each one.
3. Feasible actions and the transition induced by every action profile.
4. What each player observes when acting; information sets and beliefs.
5. When actions become public and whether moves within a stage are simultaneous or sequential.
6. Terminal outcomes, payoffs, payoff dates, outside options, and discount convention.
7. Horizon, recurrence or absorbing states, and requested solution concept.
8. Tie-breaking, equilibrium selection, refinements, and off-path-belief restrictions, but only if stated as primitives or authorized protocol choices.

Do not introduce a missing action, observation, timing convention, tie-break, selection, or continuation protocol inside a proof. If any omission can change incentives, label it `pending protocol decision`, explain the alternatives, and pause that branch.

Use the tables in `references/templates.md`. For an audit, reconstruct this contract from the actual primitives rather than trusting theorem labels or prior summaries.

### Gate 1 — Define sufficient states

Index each decision problem by a state key that retains everything relevant to current feasible actions, transition probabilities, beliefs, and payoffs. Depending on the game, include:

- calendar stage or remaining horizon;
- public history and payoff-relevant private information;
- active players, proposer or mover, institution, quota, or contract regime;
- public belief or sufficient posterior statistic;
- inherited promises, stocks, reputations, budgets, or other state variables.

Justify every history compression. Two histories may share one state only if all players face the same continuation game under the selected equilibrium concept. In imperfect-information games, respect information sets: a player cannot condition an action on a node it cannot distinguish.

### Gate 2 — Build the continuation DAG or detect cycles

Create one node for each distinct continuation problem. Draw a dependency from node `x` to every later continuation whose solution `x` needs. Record dependencies with the `depends_on` field in the manifest format from `references/templates.md`.

Then:

- check for missing continuation branches;
- check whether two nominally separate branches share a continuation object;
- detect cycles before scheduling work;
- identify terminal or absorbing problems;
- separate true graph independence from merely having the same round label.

For nontrivial finite games, run:

Substitute `DIRETORIO_DA_SKILL` with the installed package directory. The input path is relative to the project or absolute.

```bash
python3 "DIRETORIO_DA_SKILL/scripts/check_game_dag.py" path/to/game_dag.json
```

The path is relative to this skill directory when invoking the bundled script. A cyclic manifest is evidence that reverse-topological backward induction is inapplicable, not permission to delete the cycle.

### Gate 3 — Solve leaf decision problems

A terminal outcome has payoffs but no action. A leaf decision problem is the last state at which someone acts and therefore maps actions directly into terminal outcomes. Solve every leaf decision problem from its own primitives. At minimum export:

- equilibrium strategies, including mixed strategies if needed;
- beliefs and Bayes updates where applicable;
- terminal payoffs measured at that node's date;
- existence, uniqueness, multiplicity, or equilibrium correspondence;
- binding inequalities, boundary behavior, and tie cases;
- assumptions and equilibrium-selection inputs actually used.

Apply no discount merely because the value will later be used by an earlier stage. Leaf continuation values stay in native-date units. Test that a leaf solution does not depend on earlier-stage parameters that cannot affect that continuation game.

In persistent mode, mark a leaf node `pass` only after giving it a stable content hash. Serialize the exact continuation interface as UTF-8 Markdown or canonical JSON and hash that file with `scripts/hash_artifact.py`; do not hash an improvised summary that differs from the object consumed downstream.

### Gate 4 — Freeze the continuation interface

For every closed node, publish a continuation contract:

```text
state id -> strategies; beliefs; payoff vector or correspondence;
native payoff date; admissible selections; assumptions; artifact hash
```

A predecessor may consume only that interface. Map the continuation into the predecessor's payoff date exactly once, for example `beta * C_next` when one period separates the decisions. State whether an outside option is immediate, delayed, or chosen against a continuation; never infer this from notation.

If the continuation is set-valued, preserve the set unless the game supplies a selection mechanism. Sensitivity to continuation selection is a result to report, not a nuisance to conceal.

### Gate 5 — Recurse backward

At a nonterminal node:

1. Import the frozen interfaces of all `depends_on` nodes.
2. Enumerate each feasible action and its induced successor state.
3. Convert successor payoffs to the current decision date once.
4. Derive sequential best responses and beliefs under the chosen solution concept.
5. Check deviations, boundary actions, off-path histories, and feasibility.
6. Export the resulting continuation interface and, in persistent mode, hash it.
7. Move to predecessors only after this node passes.

If an imported interface is insufficient, reopen the continuation node. Do not fill the gap locally.

### Gate 6 — Parallelize only ready antichains

Parallel work is safe only for nodes that are all ready: every dependency is `pass`, every dependency hash is frozen, and no candidate node is an ancestor of another candidate.

Consequences:

- Nodes in the same round may still be dependent.
- Nodes in different rounds may be independent in unusual games; graph structure, not labels, decides.
- Alternative institutions or branches may run in parallel only after their shared continuations and protocol gates close.
- Review may run in parallel across closed nodes, but no reviewer may validate a predecessor against a moving continuation.

Before dispatching agents, give each agent exactly one node or ready antichain plus the frozen continuation contracts. Forbid local rederivation of dependencies. Use `--candidate` to check a proposed batch:

```bash
python3 "DIRETORIO_DA_SKILL/scripts/check_game_dag.py" path/to/game_dag.json --candidate state-a state-b
```

### Gate 7 — Audit solution and execution

Run both substantive and dependency audits.

Substantive checks:

- sequential rationality at every reached information set;
- Bayes consistency on path and explicit treatment off path;
- complete action and terminal-branch coverage;
- feasibility and probability bounds;
- correct handling of equality and tie cases;
- equilibrium existence and multiplicity;
- small-game enumeration or numerical checks when useful.

Dependency checks:

- terminal invariance to irrelevant earlier-stage parameters;
- exactly-one discount between adjacent payoff dates;
- no node began before all recorded dependencies passed;
- recorded dependency hashes match the current artifacts;
- changing an upstream artifact invalidates every descendant;
- logs show actual reverse-topological execution, not merely a plan that stated it.

For an execution audit, translate orchestrator logs into monotonically increasing `started_order` and `passed_order` event indices in the manifest, then run:

```bash
python3 "DIRETORIO_DA_SKILL/scripts/check_game_dag.py" path/to/game_dag.json --require-execution-order
```

This catches a predecessor that began prematurely even if all artifacts happen to be `pass` by the end of the session.

Use a cold reviewer to reconstruct at least one leaf decision problem from primitives without seeing the proposed answer. For consequential work, keep implementer and reviewer separate. A reviewer who finds an upstream error reopens that node and invalidates all downstream derivations and reviews.

## Required deliverable

Unless the user requests a narrower output, provide:

1. Game contract and information-set table.
2. Sufficient-state definition and justification.
3. Continuation DAG or recursive fixed-point map.
4. Readiness/parallelization schedule.
5. Terminal solutions and frozen continuation interfaces.
6. Backward derivation with payoff-date conversions visible.
7. Equilibrium strategies, beliefs, payoffs, multiplicity, and selection status.
8. Audit ledger with statuses: `proved`, `checked numerically`, `conjecture`, `pending`, or `rejected`.
9. Invalidation statement identifying what must be redone if a continuation changes.

Do not call a proof complete when only the algebra passed but the extensive form, beliefs, dependency order, or selection problem remains unresolved.

## Failure patterns to flag

Immediately flag any of these:

- deriving an earlier action while guessing later behavior;
- writing an earlier-stage value into a terminal-stage incentive constraint;
- discounting a terminal value internally and again when importing it;
- conditioning on an unobserved node inside an information set;
- treating a continuation game as a proper subgame when it cuts an information set;
- omitting a feasible action or terminal branch because it is inconvenient;
- imposing pooling, rejection, delay, or a tie-break without verifying incentives or primitive support;
- silently choosing one equilibrium from a continuation correspondence;
- scheduling work by round names rather than graph readiness;
- declaring backward induction in the plan while logs show ancestor and descendant work in parallel.

## Resources

- `references/templates.md`: contract, information-set, state, continuation, manifest, and audit templates.
- `scripts/check_game_dag.py`: validates dependencies, cycles, frozen hashes, readiness, candidate parallel batches, and downstream invalidation.
- `scripts/hash_artifact.py`: computes reproducible SHA-256 identifiers for frozen continuation interfaces.
- `scripts/test_check_game_dag.py`: regression tests for the verifier.
