# Integration 9A — Query Suite Notes

---

## Q1 — Authors at NeurIPS

**Intent:** Find every author who has at least one paper published at NeurIPS.

**Result:** 17 authors.
- :author000
- :author001
- :author100
- :author004
- :author111
- ...

---

## Q2 — Papers per topic

**Intent:** Count how many papers belong to each topic to understand the research distribution across the dataset.

**Result:** 24 topic rows.
- :topic_vision-transformers — 8
- :topic_language-models — 6
- :topic_knowledge-graphs — 5
- :topic_multimodal — 5
- :topic_self-supervised — 5
- ...

---

## Q3 — Canonical coauthor pairs

**Intent:** List every unique unordered pair of authors who have co-authored at least one paper together, with no duplicate (a,b)/(b,a) rows.

**Result:** 215 pairs.
- :author000 / :author001
- :author000 / :author004
- :author000 / :author005
- :author000 / :author022
- :author000 / :author035
- ...

---

## Q4 — Papers and DOIs

**Intent:** List all papers with their DOI where one exists, while still including papers that have no DOI with the DOI field left unbound.

**Result:** 80 papers total.
- :paper000 — "10.1000/p000"
- :paper001 — (unbound)
- :paper002 — (unbound)
- :paper003 — "10.1000/p003"
- :paper004 — (unbound)
- ...

---

## Q5 — Prolific authors (ASK)

**Intent:** Ask whether any single author has contributed to more than 10 papers in the dataset.

**Result:** true

---

## Q6 — 2023 papers with authors (CONSTRUCT)

**Intent:** Build a subgraph of authorship triples limited to papers published in 2023.

**Result:** 31 triples of the form `:paper :authoredBy :author`.

---

## Q7 — Top 5 most-cited

**Intent:** Identify the five papers with the highest citation count using the literal citationCount property, ordered from most to least cited.

**Result:**
- :paper063 — 485
- :paper043 — 475
- :paper004 — 473
- :paper007 — 470
- :paper048 — 470

---

## Q8 — "Hinton" via SKOS

**Intent:** Find all authors whose name matches "Hinton" via either their canonical skos:prefLabel or an alternative skos:altLabel, catching name variants missed by a single-label lookup.

**Result:** 2 authors.
- :author000 — matched via skos:prefLabel
- :author007 — matched via skos:altLabel