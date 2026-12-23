# non-designer-design

An agent skill for people who are not designers — and for the AI agents
working with them — to make slides, documents, SNS images, ads, web
pages, and UI that actually communicate.

The core idea: designs by non-designers rarely fail for lack of taste.
They fail because the audience and next action were never decided,
because everything shouts at the same volume, and because each AI
revision quietly changes parts nobody asked to change. This skill
fixes the order of work:

1. **Decide the job first** — who sees it, at what size, and what they
   should do next. No colours or fonts before that.
2. **Structure before decoration** — one claim per page, a designed
   reading order, grouping by relationship, no duplicated messages.
3. **Replace taste with numbers** — a small rule table for spacing,
   type sizes, alignment axes, and colour roles, reused on every page.
4. **Brief AI with change / keep / done** — what to change, what must
   not move, and what counts as finished. Never just "make it nicer".
5. **Verify the real thing** — export at the actual size and format,
   compare before/after at the same size and position, and classify
   every check as *verified / needs fix / unverified*. Never report
   something as checked that was not opened.

Classic design lenses are woven into the process: proximity /
alignment / repetition / contrast and Gestalt grouping, signal-to-noise
and the 3-second glance test, data-ink for charts, affordance /
signifier / feedback for interactive screens, multimedia-learning
principles for explanation, and WCAG 2.2 numeric floors for contrast
and target size. Where the classics disagree — projected slides versus
documents meant to be read, whitespace versus density — the skill
picks by medium instead of applying one rule everywhere. See
[references/principles-map.md](skills/non-designer-design/references/principles-map.md)
for who each idea comes from and where it is used.

It ships with a **120-item pre-publish checklist across 12 areas**
(manuscript proofing, information priority, typography, whitespace and
alignment, colour, photos and icons, diagrams and charts, slides,
SNS images and ads, web and UI, export, and before/after comparison)
that an agent can run item by item.

## Install

```bash
npx skills add nomuman/non-designer-design
```

Or copy `skills/non-designer-design/` into your agent's skills
directory (Claude Code, Codex, and other Agent Skills compatible
tools).

## Usage

Ask your agent things like:

- 「このスライド、非デザイナー向けデザインの手順で添削して」
  (Review this slide using the non-designer design process)
- "Make an SNS image for this event. Decide the audience and next
  action first, then show me the numeric rules before generating."
- 「公開前に120項目チェックリストの関係する分野で確認して、
  確認済み／要修正／未確認に分けて報告して」

See [examples/before-after/](examples/before-after/) for a worked
before/after slide remake, [examples/zoonote/](examples/zoonote/)
for a real public-repository UI screen diagnosed and remade, and
[examples/review-report.md](examples/review-report.md) for the shape
of a review this skill produces.

## Contents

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
