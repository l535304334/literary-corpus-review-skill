# v2.0.0 verification record

Windows, 2026-12-11. Codex CLI `0.174.0-alpha.17` using a ChatGPT session. All fixtures were fictional. Model turns were independent and run in disposable directories. Invocation traces were reviewed locally. Runtime messages claiming to have used a skill were excluded as evidence.

## Discovery and routing

`skills/list` returned one enabled user-scope entry in both the project and an unrelated directory, with the expected UI metadata. The CLI tests observed completed file reads returning the installed SKILL.md through the runtime's Node tool. Where the Windows shell helper could not start, the runtime's Node file reader performed the successful operation. Negatives ran to completion without a Skill read. This table describes the observed trials.

| Case | Status | Evidence |
|---|---|---|
| Explicit | PASS | Completed read item_4. W01-v2 line 4 quoted and identified |
| Natural-language overview | PASS | Completed read item_4. Two works and three versions read before the W03 addition. Six research and production files generated |
| Author comparison | PASS | Completed read item_4. Same-genre contrast using W02 and W04 |
| Incremental research | PASS | Completed read item_4. W03 changed the earlier claim. The demonstration also retains before-and-after hypotheses |
| Report and briefing request | PASS | Completed read item_3. Separate report, presentation and evidence drafts for the text-only prompt. Binary production independently verified on the demonstration below |
| Missing page | PASS | Completed read item_5. 2/3 works fully read, scan 0/1 pages, exposure of the gap and date separation |
| Relation types and bias | PASS | Completed read item_3. Separates parallel, sequence, two directions of feedback, and inclusion in a toy model. Evaluates literary effects rather than adding credit for age |
| Editing | PASS | No Skill read and meaning preserved |
| Technical explanation | PASS | No Skill read. Explains stale-cache behavior |
| Desktop UI | NOT VERIFIED | The installed runtime was queried through its app-server protocol. No direct UI selection or desktop model-turn proof |
| Claude Code | NOT VERIFIED | Local CLI identified. Its user-scope installation and invocation were not tested |

## Research, output and public scope

- **PASS**. Independent forward reading corroborated the W03 counterexample and the W01 version distinction. The public study covers 3/3 in-scope works across 4 versions and uses 22 exactly matched line-level quotations. Claims remain limited to the supplied fictional sample.
- **PASS**. The public report is editable DOCX with a matching 4-page Office-rendered PDF. The five-slide PPTX has editable text, native relationship shapes and speaker notes, with a matching PDF and full-deck preview. Microsoft Word and PowerPoint were used for PDF rendering. Poppler rendered every page for visual review.
- **PASS**. Visual review detected an isolated scope paragraph and a missing relationship diagram in the first render. The final render moves the scope to the argument and adds the evidence-led comparison table and editable presentation branches. The final storyboard reflects the rendered deck.
- **PASS**. Agent Skills front matter and Codex UI metadata, relative links, sample quotes, archive integrity and installed-source bytes were checked. Publish inputs are limited to the Skill, licensed synthetic corpus, reviewed synthetic outputs, validators and release documentation.
- **NOT VERIFIED**. Long-running interruption recovery on a large corpus and across every advertised file format. This demonstration uses text and one deliberately unavailable scan. DOCX and PDF and PowerPoint were checked on output. HTML output remains a workflow option.

Routing varies by model, task and installation. These checks establish bounded examples and leave other clients and corpus sizes open.
