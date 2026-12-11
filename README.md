# 拈雪庐·创作全景研究 Skill

**给 Codex 用的文学语料研究 Skill。** 把作品集、不同年代的稿本，或可能推翻旧判断的新作交给它。它会从实际词句出发，追踪创作机制和历时变化，并把每个重要判断连回原文、反例和适用范围。

[English](README.en.md) · [下载 Skill 安装包](https://github.com/l535304334/literary-corpus-review-skill/releases/download/v2.0.0/literary-corpus-review-v2.0.0.zip) · [v2.0.0 发布页](https://github.com/l535304334/literary-corpus-review-skill/releases/tag/v2.0.0) · [看一次完整研究](examples/demo/README.md)

## 适合做什么

| 你想回答的问题 | 可以交付什么 |
| --- | --- |
| 一位作者的作品群有哪些持续出现的写法？ | 代表段落细读、跨篇规律、竞争解释和独立文学评价 |
| 作者的写法在哪里发生了变化？ | 初稿、修订和发表版本的对读，附日期、原文定位与比较边界 |
| 新作会不会推翻已有判断？ | 保存原命题与旧证据，记录反例以及具体修订 |
| 发现之间有什么关系？ | 按证据画出时序、并列、反馈、包含、张力或条件分叉 |
| 怎样交付和汇报？ | Markdown 报告与引文索引，按需提供 DOCX、PDF、可编辑 PPTX、分镜和讲稿 |

研究从语料建档开始，记录已读范围、未知日期和不可读部分。先观察措辞与局部艺术效果，再跨篇归纳，主动找反例，最后解释规律在什么条件下成立。可以只做一次有证据的对读，也可以完成作家论、研究报告和汇报。

## 看一个实际例子

在原创虚构语料《渡口练习》中，《水尺》和《雨布》支持“日常器物保存余痕”的初步判断。增量小说《停航公告》却把带有信息的纸转向墙面，迫使研究把结论收窄到痕迹能够被人感知、读取和解释的情形。样例保留了修订前后的命题，以及每条判断所据的原文。

[五份作品与稿本](examples/corpus/README.md) · [研究报告](examples/demo/report.pdf) · [引文索引](examples/demo/evidence.csv) · [命题修订与关系模型](examples/demo/models.md) · [可编辑汇报](examples/demo/briefing.pptx)

![五页汇报样例，含文本细读与关系图](examples/demo/briefing-preview.jpg)

## 下载安装到本地

**通用安装方式**

1. [下载 v2.0.0 Skill ZIP](https://github.com/l535304334/literary-corpus-review-skill/releases/download/v2.0.0/literary-corpus-review-v2.0.0.zip)。ZIP 内已经包含完整的 `literary-corpus-review` 文件夹。
2. 把这个文件夹解压到对应的 `.agents/skills` 目录。用下表核对解压后的 `SKILL.md` 路径。

| 使用范围 | 解压完成后应看到的文件 |
| --- | --- |
| Windows 用户级，跨项目可用 | `%USERPROFILE%\.agents\skills\literary-corpus-review\SKILL.md` |
| macOS/Linux 用户级，跨项目可用 | `~/.agents/skills/literary-corpus-review/SKILL.md` |
| 仅当前项目 | `<项目根目录>/.agents/skills/literary-corpus-review/SKILL.md` |

3. 打开新的 Codex 会话，复制下方提示词试用。如果选择器里仍找不到条目，检查解压层级后重启 Codex。升级前把旧版移出 Skill 发现目录，保留副本供回退。 [Codex 官方发现规则](https://developers.openai.com/codex/skills)

**Windows PowerShell 用户级安装**

以下命令会下载并校验安装包。检测到已有同名 Skill 时停止，由你决定何时替换。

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

### 开始研究

> $literary-corpus-review 阅读这个目录里的文学作品，对照初稿和修订稿，找出跨篇规律与反例，交付能查回原文的报告和五分钟汇报。

也可以直接用自然语言描述研究。建议明确语料目录、采用版本和交付格式。这个流程面向作品群研究，快速润色、单篇简评或技术文档摘要适合使用常规对话。

## 验收、兼容性和目录

安装无需 Python。生成 DOCX、PDF 或 PPTX 时需要宿主具备相应的制作和渲染能力。扫描件须检查实际页面。Windows Codex CLI 已验证发现、显式调用、六项自然语言正例和两项负例。桌面端实际调用和 Claude Code 尚未验证。 [验收结果](evals/results.md) · [可复现评估](evals/README.md)

| 路径 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) 与 `agents/` | Skill 入口和 Codex 选择器配置 |
| `references/` 与 `assets/templates/` | 研究协议、质量门槛、报告与分镜模板 |
| `examples/corpus/` 与 `examples/demo/` | 虚构语料与真实运行形成的公开成果 |
| `evals/` 与 `scripts/` | 验收证据、打包校验与示例渲染 |

[变更记录](CHANGELOG.md) · [MIT 许可](LICENSE)
