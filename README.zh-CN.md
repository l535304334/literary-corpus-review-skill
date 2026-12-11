# 拈雪庐·创作全景研究

[English](README.md)

面向文学语料、作家作品群及创作者整体评价的 Agent Skill。适合数字人文、编辑研究、作家论和作品集比较。围绕文本证据开展细读与跨篇归纳，追踪创作变化，并用反例检验整体判断。

## 研究怎么做

按唯一作品建档，关联初稿和重稿，逐篇读取正文并登记未读范围。对关键发现追踪词句、艺术效果、跨篇规律、生成机制及其成立条件。反例出现后保存旧命题，并记录哪一部分值得保留。绘图先识别并列、时序、反馈、包含、张力或条件分叉等关系。根据交付需求生成论证完整的报告，以及面向听众重新组织证据的汇报。

输入可以是作品集、带版本日期的稿件，或已有研究与新增作品。按宿主阅读能力处理各格式，图像和扫描页需查看实际版面。通常交付语料清单、引文索引、研究报告与关系模型，可按需交付 DOCX、PDF 或 PPTX。工作流适用于有明确研究问题的作品群。单篇简评、润色、摘要、诗歌代写或技术文档另有更合适的处理方式。

## 安装与调用

下载 Release 的安装 ZIP，将其中的 `literary-corpus-review/` 解压至用户目录下的 `.agents/skills/`。Windows 路径为 `%USERPROFILE%\.agents\skills\literary-corpus-review\`；项目范围可解压至项目根的 `.agents/skills/`。升级前将旧版移动到所有发现目录以外并保留副本。新会话仍无条目时重启 Codex。自动选择取决于模型对任务的判断。Claude Code 已有兼容目录规范，本项目未验收其运行。 [Codex 官方说明](https://developers.openai.com/codex/skills)

- **自然语言**：“读完这一批作品，判断作者的语言和创作机制怎样演变，并用反例检查你的结论。”
- **显式调用**：“`$literary-corpus-review` 对这组作品做创作全景研究，输出有引文索引的报告和五分钟研究汇报。”

## 公开演示与开发

- [虚构作品集](examples/corpus/README.md)
- [研究报告、关系图与汇报](examples/demo/README.md)
- [行为评估用例](evals/README.md)
- [已观测的验收结果](evals/results.md)

核心入口是 [SKILL.md](SKILL.md)，研究和制作决策位于 `references/`，模板位于 `assets/templates/`。按英文说明运行静态校验、复核示例引文或制作安装 ZIP。此项目实行 [MIT 许可](LICENSE)。
