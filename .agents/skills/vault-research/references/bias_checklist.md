# Bias checklist (apply per note, record in the report's "Reviewer assessment")

Rate each item **OK / Minor / Major** with line numbers and evidence (source + pdf page).

## A. Grounding
1. **Fabrication** - quotes NOT_FOUND after manual `find`/`search`/`show` checks.
2. **Altered quotes** - wording inside quote marks differs from the source (ALTERED/CLOSE).
3. **Misattribution / splicing** - real text credited to the wrong author, or fragments joined across places.
4. **Context flip** - verbatim quote, but the source presents it as a view it rejects, a hypothesis, or another author's claim.
5. **Out-of-corpus reliance** - author-year cites that resolve to no stored PDF, or untagged external knowledge.

## B. Selection
6. **Cherry-picking** - for each core claim, `search` for qualifying/contrary terms (e.g. "however", "no significant",
   "failure", "risk", "recentraliz", "dependence", "inequality"). If the corpus contains counter-evidence the note
   omits, flag it with the page.
7. **Unused corpus** - scan `_SUMMARY.md` "never used" list; any unused PDF directly on the note's topic is a
   selection problem until justified.
8. **Source concentration** - one source >40% of uses, or a note resting on 1-2 sources, is fragile.
9. **Case concentration** - country mention counts (e.g. Indonesia dominance) generalized to "archipelagic
   federations" without saying the evidence is from one (non-federal) case.

## C. Strength of claims
10. **Overclaiming** - note is more certain than the source (source "may/suggests" → note "shows/always").
    Compare certainty vs hedge word counts, then check specific sentences against the page.
11. **Causal inflation** - correlational/descriptive source cited for a causal claim.
12. **Synthesis presented as finding** - the author's own model/formula/argument written as if a source
    established it (e.g. the vault's transfer formula). Must be tagged `[synthesis]`.
13. **Source quality** - preprints, lecture slides, syllabi, low-tier journals, or sources flagged
    "identification uncertain" carrying a key claim without corroboration.
14. **Normative language** - evaluative words ("honest", "obviously", "the right default") that argue rather
    than report; keep only where clearly the author's stated position.

## D. Balance
15. **Missing disagreement** - sources that disagree on definitions or effects (see the corpus's
    decentralization critiques, e.g. Faguet, Smoke, Arends) are not represented.
16. **One-sided trade-offs** - benefits cited, costs/failure modes omitted (or vice versa).

## Output format (append to the note's audit report)

```markdown
## Reviewer assessment
Overall: <Low / Medium / High> risk of bias - <one sentence>.

| # | Item | Rating | Evidence | Fix |
|---|---|---|---|---|
| 6 | Cherry-picking | Major | L23 claims X; Arends 2020 pdf p. 12 finds the opposite for ... | Add counter-evidence sentence |
```
