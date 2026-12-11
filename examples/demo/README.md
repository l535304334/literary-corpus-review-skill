# 渡口练习 · 公开研究演示

Codex CLI 在成功读取已安装的 Skill 后，通读 [虚构语料](../corpus/README.md) 的基准部分并保存判断，再读取新增作品和修订命题。本页链接的 Markdown 与台账来自该运行。可编辑文档和演示以同一运行生成的底稿及分镜为源，追加图形与排版并经人工复核。原始运行日志保留在本机。

- **研究**　[Markdown 报告](report.md) · [语料清单](manifest.csv) · [逐字证据](evidence.csv) · [命题修订、关系边表与时间线](models.md)
- **正式报告**　[可编辑 DOCX](report.docx) · [阅读 PDF](report.pdf)
- **汇报**　[可编辑 PPTX](briefing.pptx) · [预览 PDF](briefing.pdf) · [分镜与讲稿](storyboard.md) · [演示文案数据](deck.json)
- **复核**　[运行及渲染验收摘要](../../evals/results.md)

![五页研究汇报的缩略图](briefing-preview.jpg)

研究保留了“物件引导读者回看前文”的判断。基准中的旧刻线和空布支持“余痕”，新增小说里的告示却因朝墙而使已有信息无法传达。三条支路各有限定的篇内证据。

```mermaid
flowchart TD
  C["物件与动作改变可见性"]
  C -->|"保留旧刻线 · E09"| W["《水尺》　来年复察"]
  C -->|"拎布排水 · E12–E14"| P["《雨布》　空布与感官余响并存"]
  C -->|"敞门使纸朝墙 · E18、E22"| N["《停航公告》　当场暴露遮蔽"]
```

复现可编辑样例需已有 Python、`python-docx` 和 `python-pptx`。在仓库根目录执行 `python scripts/render_demo.py examples/demo dist/demo`。用术语和量度相同的 CJK 字体打开，再从 Word 和 PowerPoint 导出 PDF。已发布的 PDF 由 Microsoft Office 渲染；不需安装生成依赖即可阅读。
