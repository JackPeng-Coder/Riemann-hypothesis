# 黎曼猜想：一场关于质数、零点与无穷的漫游

> 所以，到底什么是黎曼猜想？它是怎么被解决的？

这是一本根据 B 站视频《【漫士】所以，到底啥是黎曼猜想？怎么解决的？》整理改写的小书。它保留了原视频的叙事顺序、比喻和口吻，补上了被镜头略过的公式、注释与插图，让读者可以离开屏幕，独立读完。

**献给黎曼诞辰 200 周年（1826—2026）。**

[![封面](preview/cover.png)](Riemann-Hypothesis.pdf)

## 下载

- **[Riemann-Hypothesis.pdf](Riemann-Hypothesis.pdf)** — 39 页，A4，约 3.7 MB
- 纯白背景、浅色主题；思源宋体 / 思源黑体；公式由 KaTeX 渲染
- 三种主题色：靛蓝（术语与结构）、胭脂（公式与结论）、青绿（直觉与旁白）

## 这本书讲什么

2026 年 11 月 20 日，数学家莱文特·阿尔伯格（Levent Alpöge）宣布，他与 AI 模型 Claude 合作，证明了困扰人类 167 年的黎曼猜想，以及它在狄利克雷 L 函数上的推广。第二天，Lean 与 Mathlib 社区确认，这套约 1700 万行的形式化证明通过了独立核验。

这本书从十二颗石子讲起，一路走到复平面、ζ 函数、零点、显式公式与 2026 年的那场证明。它想回答四个问题：

1. 质数到底有什么特别的？
2. 一个复变函数的零点，为什么能管住质数的分布？
3. 黎曼猜想到底在猜什么？
4. AI 是怎么参与证明的，人类数学又该走向何方？

## 目录

- **上篇　质数与 ζ**
  - 序章　一条来自未来的消息
  - 第一章　质数：算术的原子
  - 第二章　ζ 函数：把质数写成一首歌
- **中篇　复平面上的零点**
  - 第三章　复数：给质数装上一对耳朵
  - 第四章　临界线：复平面上的景观
  - 第五章　显式公式：质数的交响波
- **下篇　证明之后**
  - 第六章　零点之外：黎曼猜想的意义
  - 第七章　开 AI 挖掘机的人
  - 尾声　写给下一个两百年
  - 附录　公式、年表与延伸阅读

## 阅读配色

| 颜色 | 用途 |
|---|---|
| 🟦 靛蓝 | 术语、定义、章节结构 |
| 🟥 胭脂 | 公式、定理、关键结论 |
| 🟩 青绿 | 直觉、旁白、引语 |

## 关于 2026 年的证明

书中关于阿尔伯格—Claude 证明的叙述，依据公开报道、作者说明与 Lean/Mathlib 社区公告。截至 2026 年 12 月：

- Lean/Mathlib 社区已确认，代码最终证明的顶层命题与标准数学库中的黎曼猜想一致，且没有使用额外公理；
- 克雷数学研究所的百万美元奖金仍在评审流程中，形式化验证并不自动等同于期刊同行评议；
- 证明的人类可读版本仍在全球数学界的整理与压缩之中。

## 从源码构建

需要 Python 3.10+、Node.js 18+、Microsoft Edge（或 Chromium）。

```bash
# 1. 安装依赖
npm install
python -m pip install playwright pymupdf qrcode pillow

# 2. 生成插图与二维码
python gen_assets.py
python gen_more_assets.py
python gen_strip.py
python gen_qr.py

# 3. 排版、渲染、加页码与书签
python build.py
```

生成的 PDF 为 `Riemann-Hypothesis.pdf`。`build.py` 会先渲染一版带隐形页码标记的草稿，检测每章起始页，再把 TOC 页码填回去，最后用 PyMuPDF 加上页眉、页码与 PDF 书签。

## 字体与工具

- 正文：思源宋体 Source Han Serif SC（SIL Open Font License 1.1）
- 标题与注释：思源黑体 Source Han Sans SC（SIL Open Font License 1.1）
- 公式：KaTeX（MIT License）
- PDF：Chromium/Edge 打印 + PyMuPDF 后处理
- 插图：mpmath / Python 生成 SVG，无外部图片

字体通过 npm 包 `@retainpdf/font-source-han-serif-sc` 与 `@fontpkg/source-han-sans-sc` 安装。

## 致谢

- 原视频：**漫士沉思录**，[BV1pB15zkET9](https://www.bilibili.com/video/BV1pB15zkET9/)
- 感谢中国科学技术大学申屠老师对原视频的帮助
- 感谢 Lean/Mathlib 社区、阿尔伯格，以及所有让黎曼猜想走到今天的人

## 版权

本书根据原视频整理改写，**不是逐字稿**；视频内容的版权归原作者所有。文字整理、排版、插图与代码由 JackPeng-Coder 完成。代码部分以 MIT License 开源；PDF 仅供学习与交流，请勿用于商业用途。

如果这本书让你对质数多看了一眼，它就完成了自己的任务。
