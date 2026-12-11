# Literary Corpus Review Skill

**A Codex Agent Skill for researching a body of literary work.** Give it a collection, dated revisions, or new works that challenge a previous reading. It builds an argument about how the writing works, with passages a reader can check and a record of what changed the conclusion.

[简体中文](README.zh-CN.md) · [Download Skill ZIP](https://github.com/l535304334/literary-corpus-review-skill/releases/download/v2.0.0/literary-corpus-review-v2.0.0.zip) · [Release v2.0.0](https://github.com/l535304334/literary-corpus-review-skill/releases/tag/v2.0.0) · [See a completed study](examples/demo/README.md)

## What you can study

| Question | What the Skill produces |
| --- | --- |
| What distinguishes this writer across a collection? | Close readings, cross-work patterns, competing explanations, and an independent critical judgment |
| How did the writing change? | A comparison of drafts and published versions with dates, source locations, and the limits of the comparison |
| Does a new work contradict the previous study? | A recorded revision of the earlier claim, preserving both the original evidence and the counterexample |
| How do the findings fit together? | An evidence-linked relationship model with distinct forms for chronology, feedback, hierarchy, contrasts, and conditional branches |
| How can the results be shared? | A Markdown study and evidence index, with optional Word and PDF reports or an editable briefing with a storyboard and speaker notes |

The workflow starts by inventorying works and editions. It records actual reading coverage and unreadable material. It then moves from wording and local effects to cross-work claims, tests alternatives, and marks what each finding can reasonably explain. A researcher can stop after a focused comparison or carry the evidence through a full author study and presentation.

## See the method in use

In the fictional *Ferry Studies*, a revised essay and a poem suggest that everyday objects preserve traces. A later short story keeps the object in view but turns the announcement toward a wall. The counterexample narrows the proposed mechanism: visible traces help characters and readers revisit events only when someone can perceive and interpret them.

[Five texts and drafts](examples/corpus/README.md) · [Report](examples/demo/report.pdf) · [Evidence index](examples/demo/evidence.csv) · [Claim revisions and timeline](examples/demo/models.md) · [Editable presentation](examples/demo/briefing.pptx)

![Five-slide public example with close reading and a relationship model](examples/demo/briefing-preview.jpg)

## Download and install locally

**Manual install on Windows, macOS or Linux**

1. [Download the v2.0.0 Skill ZIP](https://github.com/l535304334/literary-corpus-review-skill/releases/download/v2.0.0/literary-corpus-review-v2.0.0.zip). The release asset already has the required folder name and layout.
2. Extract the included `literary-corpus-review` folder into the appropriate directory below.

| Scope | Where the extracted `SKILL.md` should end up |
| --- | --- |
| User-wide on Windows | `%USERPROFILE%\.agents\skills\literary-corpus-review\SKILL.md` |
| User-wide on macOS or Linux | `~/.agents/skills/literary-corpus-review/SKILL.md` |
| One project | `<repo>/.agents/skills/literary-corpus-review/SKILL.md` |

3. Open a new Codex session and try the prompt below. If the Skill is missing from the selector, restart Codex and check the path. For upgrades, move the previous copy outside the discovery folders before extracting the new one. [Codex skill discovery](https://developers.openai.com/codex/skills)

**PowerShell installation for the current Windows user**

```powershell
$skillRoot = Join-Path $env:USERPROFILE '.agents/skills'
$skillDir = Join-Path $skillRoot 'literary-corpus-review'
if (Test-Path -LiteralPath $skillDir) { throw "Skill already installed at $skillDir. Move it outside .agents/skills before upgrading." }

$skillZip = Join-Path $env:TEMP "literary-corpus-review-$([guid]::NewGuid()).zip"
Invoke-WebRequest 'https://github.com/l535304334/literary-corpus-review-skill/releases/download/v2.0.0/literary-corpus-review-v2.0.0.zip' -OutFile $skillZip -ErrorAction Stop
if ((Get-FileHash -LiteralPath $skillZip -Algorithm SHA256).Hash -ne '49d7e656c39f8359383eef986db1b2cc3252ae798a7dbb82c1e9dbaac51d9913') {
    throw 'Skill ZIP checksum mismatch.'
}
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
Expand-Archive -LiteralPath $skillZip -DestinationPath $skillRoot -ErrorAction Stop
Get-Item -LiteralPath (Join-Path $skillDir 'SKILL.md') -ErrorAction Stop
```

### Start a study

> $literary-corpus-review Read the works in this folder. Compare the early and revised drafts, identify what holds across works and what fails under counterexamples, and deliver a report and a five-minute briefing.

You can also describe the task in natural language. The explicit name is useful when you want to select this workflow directly. To keep the scope clear, provide the corpus path, which editions to include, and the formats you need.

## Compatibility and evidence

The Skill consists of instructions, references, and templates. Installation requires no Python environment. Rendering Office or PDF deliverables depends on the tools available to the agent. Existing files can be supplied as TXT or Markdown, or in other formats the host can actually read. Scans and images require checking the visible pages.

Codex CLI discovery, explicit invocation, six natural-language positives and two negatives were verified on Windows. Direct desktop UI invocation and Claude Code were not verified. [Verification record](evals/results.md) · [Repeatable evaluation prompts](evals/README.md)

## Repository map

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) and `agents/` | Skill entry and Codex selector metadata |
| `references/` and `assets/templates/` | Research protocols, quality gates, report and presentation templates |
| `examples/corpus/` and `examples/demo/` | Fictional source texts and the completed study, evidence, and presentation |
| `evals/` and `scripts/` | Evaluation evidence, package checks, and example rendering |

To check the source or build the installable ZIP yourself, install PyYAML in a local Python environment and run the following from the repository root. [Changelog](CHANGELOG.md) · [MIT License](LICENSE)

```sh
python scripts/verify.py
python scripts/verify.py --package literary-corpus-review-v2.0.0.zip
```
