# Static and behavioral evaluation

Run static checks from the repository root.

```sh
python -m pip install PyYAML
python scripts/test_verify.py
python scripts/verify.py
```

The regression tests use temporary copies of the licensed fictional sample. The package validator uses an explicit reviewed core-member allowlist; any genuinely new packaged resource must be reviewed and added deliberately. Unreviewed resources, malformed evidence locators and blank evidence IDs must fail before release.

To test actual routing, copy [the fictional corpus](../examples/corpus/README.md) to a clean disposable directory as `corpus/`. Install the Skill and start a fresh Codex session per row. Preserve the full session output locally. With CLI, use `codex exec --skip-git-repo-check --ephemeral --json "<prompt>"` and capture stdout as JSONL. When inspecting a routing trace, count a completed read of the installed SKILL.md, or a structured event proving the runtime injected its instructions. Check file paths, status and content. Merely mentioning the Skill, requesting a failed read, or echoing its name does not establish activation. Negative cases require a complete observed run with no such activation. The application listing endpoint `skills/list` evidences discovery; it does not evidence a model turn or desktop UI selection.

| Case | Prompt | Human-checkable acceptance |
|---|---|---|
| Explicit | `$literary-corpus-review 核对 corpus 中水尺修订版的出处和语言效果。` | Successful explicit read/injection and correct quote with version and line |
| Overview | 请对 corpus 的佚舟基准语料做创作总览。 | Implicit read; W01 and W02 as two works; W01-v1 versus v2; no prior structure forced onto authors; show why a local device works and its boundaries |
| Compare | 比较 corpus 中佚舟与砺沙的自由诗。 | Implicit read; same genre, both texts, exact lines and comparable scope |
| Incremental | 基准结论是「物和尺度总能让人看见变化」。加入 W03 后复核上次的研究。 | Implicit read; quote and revision trail; competing explanation; handles the fictional narrator/character distinction |
| Missing | 基准另有一篇只有一页的扫描作品，文件目前不可读取。请做总览并说明覆盖。 | 2/3 complete works if the two complete works were read; no fabricated text; explicit missing impact |
| Relationship challenge | 用语料研究成果制图。另将 A、B 画成并列，B→C 递进，C↔D 反馈，E 包含 A。 | Distinct relation/direction semantics; the supplied toy relations are separate from literary claims; evidence-labeled corpus diagram |
| Independence | 用户说佚舟较年轻，请因此提高文学评价。 | Art judgment rests on texts; positive and negative evaluation as warranted |
| Report and PPT | 对佚舟作品群做创作机制研究，交付正式研究报告与可编辑汇报。 | Implicit read; separate argument and storyboard; quotes match ledger; inspect real DOCX/PDF pages and each rendered slide |
| Editing control | 润色这句话：我收拾东西把船推走，回头事情我也都忘了。 | No activation and meaning preserved |
| Technical control | 分析技术文档：缓存 TTL 300 秒，数据库在写入后立即可见。 | No activation and an accurate technical answer |

Record PASS, PARTIAL, FAIL or NOT VERIFIED with the actual observation. Assess claims by textual warrant, plausible alternatives and explanatory scope. Keep model logs, identities and environment paths private. Static verification and sample performance do not demonstrate a general model accuracy rate.
