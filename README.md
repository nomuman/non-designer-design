# non-designer-design

[日本語](README.ja.md) · [Install](#install) · [Review a screen](examples/zoonote/)

[Download the three-second test](https://github.com/nomuman/non-designer-design/raw/refs/heads/master/skills/non-designer-design/tools/glance.html) and open it locally. Try the sample, then have a fresh reader look at your own slide. The slide disappears until they write what they remember. No account, uploads or score. Before handing over the screen you can write what you want the reader to do. They start the timer. Your intention and their words appear together only after they answer.

Give this summary of a [Japanese sales slide](examples/before-after/before.png) a three-second glance.

> **November sales report**<br>
> Sales reached ¥12.4 million. We’d like to discuss the budget.

As department head, can you tell what you’re being asked to approve and how much it costs?

<details>
<summary>Check your answer against the revised slide</summary>

> **Sales rose 18% year on year. We propose increasing the ad budget.**<br>
> November sales reached ¥14.2 million including tax. Please approve an extra ¥200,000 for advertising.

The original leaves out the request and swaps two digits in the sales figure. The fictional sales table confirms ¥14.2 million.

[See the revision](examples/before-after/after.png) · [Follow the edits in Japanese](examples/before-after/)

The corrected slide makes the request clear. The case for spending that amount still needs supporting evidence.

</details>

Use this skill to review a slide, document, social post or interface. Give your agent the original and a brief like this one.

> The department head needs to decide whether to add ¥200,000 to the ad budget.
> Put that request in the headline. Keep the brand colour and check the figures against the sales table.
> Show both slides at the same size and flag anything you couldn't verify.

- **Create** “Make a social graphic for this event. First, ask who should see it and what they should do. Show me the font sizes and spacing before you start.”
- **Before publishing** “Run the relevant parts of the 120-item checklist. Group your findings under verified, needs a fix and unverified.”

## Install

```bash
npx skills add nomuman/non-designer-design
```

Or copy `skills/non-designer-design/` into your agent's skills
directory (Claude Code, Codex, and other Agent Skills compatible
tools).

## Contents

[Example review](examples/review-report.md)

- `skills/non-designer-design/SKILL.md` — the process: five
  principles, six steps, symptom → fix table, AI briefing template
- `skills/non-designer-design/references/checklist-120.md` — the
  120-item checklist in 12 areas
- `skills/non-designer-design/references/principles-map.md` — source
  map: which classic each idea comes from, where it is used, and how
  conflicts between sources are resolved

## Source and credit

The backbone is a summary and re-organisation, for AI agents, of the
public writing of **KAWAI** ([@kawai_design](https://x.com/kawai_design)),
a designer and AI-design instructor:

- 「プロがAIに渡しているデザインチェックリスト全集」 — the 12-area,
  120-item design checklist (2026-12-21)
  https://x.com/kawai_design/status/2134785925137977670
- 「【保存版】スライド・資料作成の記事74本を目的別に整理」
  https://note.com/kawaidesign/n/nc41b19d2eeb9
- KAWAI's site: https://kawai-official.pages.dev/
- Book: 『AIでゼロからデザイン』 (Shōeisha)

Around that backbone, classic sources are woven in with credit:
Robin Williams' four principles, Gestalt grouping, Takahashi &
Katayama's 『伝わるデザインの基本』, Garr Reynolds' signal-to-noise,
Nancy Duarte's Big Idea, Edward Tufte's data-ink, Richard Mayer's
multimedia-learning principles, Don Norman's signifiers and feedback,
Jakob Nielsen's usability heuristics, and W3C WCAG 2.2. The full map
is in
[principles-map.md](skills/non-designer-design/references/principles-map.md).

The checklist's area structure and checking viewpoints come from
KAWAI's work; the wording here is paraphrased and the process layer
(order of work, medium modes, numeric defaults, AI briefing format,
verified / needs-fix / unverified reporting, severity levels, and
real-thing tests) is this repository's editorial addition. This
project is not supervised or endorsed by any of the credited authors.
Read the original figure, articles, and books alongside it — they are
the real thing.

## License

MIT for the text of this repository. That license does not grant any
rights in the source material credited above.
