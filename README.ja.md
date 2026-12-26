# non-designer-design

[English](README.md) · [インストール](#インストール) · [画面の添削例](examples/zoonote/)

[3秒テストをダウンロード](https://github.com/nomuman/non-designer-design/raw/refs/heads/master/skills/non-designer-design/tools/glance.html)してブラウザで開くと、見本や自分の画像を隠し、初見の人が覚えていたことを元の一枚と見比べられます。画像も回答も外部に送りません。相手にしてほしいことを先に書いたら、「答えを伏せて渡す」。相手が自分で計測を始め、答えたあとで初めて二人の言葉が並びます。

部門長になったつもりで、[この売上報告](examples/before-after/before.png)を3秒だけ見てください。何に、いくら使うか、決められそうですか。

<details>
<summary>直した一枚と見比べる</summary>

決めたいのは、広告費を20万円増やすかどうか。元のスライドは11月の売上も「1,240万円」と取り違えています。架空の売上表では税込1,420万円です。

[修正後のスライド](examples/before-after/after.png) · [どこから直したか](examples/before-after/)

これで依頼の金額は読めます。20万円が妥当かを判断するには、別に根拠が要ります。

</details>

スライド、資料、SNS画像、Webやアプリの画面をAIと一緒に見直すスキルです。元の資料を添えて、こんなふうに頼めます。

> 部門長が広告費を20万円増やすか判断する一枚です。
> 見出しに依頼を出し、ブランド色は残して。数字は売上表と照合してください。
> 修正前後を同じ大きさで並べ、確認できなかったことも教えてください。

- **新しく作る**　「イベントの告知用にSNS画像を作って。まず誰に何をしてほしいかを聞き、制作前に文字サイズと余白を数値で見せてください」
- **公開前に確かめる**　「120項目のチェックリストから関係する項目を選び、確認済み・要修正・未確認に分けて報告してください」

## インストール

```bash
npx skills add nomuman/non-designer-design
```

または `skills/non-designer-design/` をエージェントのスキル
ディレクトリにコピーする（Claude Code、Codexなど Agent Skills
互換ツール）。

## 中身

[レビュー報告の見本](examples/review-report.md)

- `skills/non-designer-design/SKILL.md` — 手順本体。大原則5つ、
  6ステップ、症状→手の対応表、AIへの指示テンプレート
- `skills/non-designer-design/references/checklist-120.md` —
  12分野・120項目チェックリスト
- `skills/non-designer-design/references/principles-map.md` —
  出典マップ。どの考えが誰のもので、どこで使い、ぶつかる所を
  どう裁くか

## 出典

このスキルの骨格は、デザイナー／AIデザイン講師の **KAWAI**
（[@kawai_design](https://x.com/kawai_design)）さんの公開発信を、
AIエージェント向けに要約・再構成したものである。

- 「プロがAIに渡しているデザインチェックリスト全集」全12分野・
  120項目（2026-12-21）
  https://x.com/kawai_design/status/2134785925137977670
- 「【保存版】スライド・資料作成の記事74本を目的別に整理」
  https://note.com/kawaidesign/n/nc41b19d2eeb9
- 公式サイト https://kawai-official.pages.dev/
- 書籍『AIでゼロからデザイン』（翔泳社）

その骨格に、定番の出典をクレジット付きで編み込んだ。ロビン・
ウィリアムズの4原則、ゲシュタルト、高橋佑磨・片山なつ
『伝わるデザインの基本』、Garr Reynoldsの信号対雑音比、
Nancy Duarteの大きな一文、Edward Tufteのデータ・インク、
Richard Mayerのマルチメディア学習、Don Normanの手がかりと
フィードバック、Jakob Nielsenのユーザビリティ原則、W3C WCAG 2.2。
対応表は
[principles-map.md](skills/non-designer-design/references/principles-map.md)
にある。

チェックリストの分野構成と確認観点はKAWAIさんの発信に由来し、
本文は言い換えと手順化（仕事の順番、媒体の分け方、数値の初期値、
AIへの指示の型、確認済み／要修正／未確認の報告形式、指摘の重さ、
実物テスト）を加えた編集層である。各著者の監修・推奨を受けた
ものではない。元の図解、記事、本をあわせて読むことを勧める。

## ライセンス

このリポジトリの文章はMIT。出典として挙げた元の素材への権利を
付与するものではない。
