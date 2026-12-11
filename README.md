# Literary Corpus Review

[简体中文](README.zh-CN.md)

**An evidence-driven Agent Skill for literary corpus analysis, author-level criticism, longitudinal research, and relationship-aware visualization.**

Literary scholars, critics, editors and digital humanities researchers can use it to trace a writer's artistic decisions across a collection, revisit earlier conclusions as new work arrives, and turn close readings into auditable reports and presentations. 拈雪庐·创作全景研究 names the method's origin. The study's categories and conclusions come from the supplied texts.

## How a study works

1. Inventory works, versions and exclusions. Read the actual sources and record coverage.
2. Read openly and compare passages across independent works. Develop a claim from the observed devices, their local effects, and how they may relate to deeper mechanisms.
3. Test counterexamples, alternative explanations and version chronology. Preserve revisions in the evidence trail.
4. Model the relationships with forms that match them. Distinguish parallel, sequential, reciprocal, conditional and part–whole relations. Tie edges to text.
5. Write the argument. Produce editable Word and PDF reports or an editable slide briefing when requested. Check the rendered documents and projected slide layouts.

## Install and use with Codex

Download the versioned installation asset from the repository release, or build it from the repository root with `python scripts/verify.py --package literary-corpus-review-v2.0.0.zip` after installing PyYAML in a local environment. The ZIP contains the `literary-corpus-review/` folder. Extract it into the user's `.agents/skills/` directory so that the resulting path is `~/.agents/skills/literary-corpus-review/SKILL.md`. On Windows the directory is under `%USERPROFILE%\.agents\skills`. To upgrade, move the previous folder outside all discovery roots before installing and keep it available for rollback.

For repository scope, extract to `<repo>/.agents/skills/`. A user-level installation is available across projects. Multiple copies with the same name can produce multiple entries. Open a new session or restart Codex if the entry does not appear. [Official Codex discovery and invocation rules](https://developers.openai.com/codex/skills)

- **Natural language** — “Read this collection, compare the early and revised versions, and use counterexamples to check what holds across the author's work.”
- **Explicit** — “`$literary-corpus-review` Study these works and produce a source-linked report and a five-minute briefing.”

Model routing is semantic. For highest certainty use the explicit form. Codex is the tested target. Claude Code documents user-level skills at `~/.claude/skills/` and can consume the common `SKILL.md` format. This project's Claude Code invocation has not been verified. [Claude Code skill documentation](https://code.claude.com/docs/en/skills)

## Inputs, outputs and boundaries

Supply readable texts or actual pages, stable filenames, known version dates and the research question. TXT and Markdown require text access. PDF, DOCX, HTML, EPUB, scans and photos depend on the host's actual readers and renderers. Completeness, unreadable units, permissions, and unknown dates belong in the records. Images and scanned pages require visual checking. The workflow keeps source files intact and does not send private works to external research tools.

Typical outputs include a manifest, reading and evidence records, a Markdown study and, when requested, relation diagrams, DOCX/PDF/HTML reports and editable PPTX with storyboard and notes. The workflow supports expert judgment. It ships as instructions and templates, with deterministic checks for package structure and sample quotations. Ordinary editing, single-piece quick reviews, technical summaries and creative writing fall outside its intended routing.

## Demonstration and verification

- [Original fictional corpus](examples/corpus/README.md)
- [Research and rendered demonstration](examples/demo/README.md)
- [Reproducible test prompts and rubric](evals/README.md)
- [Observed release checks](evals/results.md)

`SKILL.md` routes the workflow, `agents/` holds Codex UI metadata, `references/` defines research and production decisions, and `assets/templates/` provides reusable report and storyboard structures. `examples/`, `evals/` and `scripts/` support public inspection and reproduction. The CI job runs static checks without model calls.

Distributed under the [MIT License](LICENSE).
