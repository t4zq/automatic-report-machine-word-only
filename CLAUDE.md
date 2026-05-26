# Claude Code 設定

このリポジトリで作業を始めたら **最初に `AGENTS.md`（存在すれば実験フォルダの `AGENTS.md`）を読むこと**。

## 絶対に守るルール

- `myreport.cls` / `myreport.sty` / `cover.tex` を実験フォルダにコピーしない（正本は `tex-common/`）
- LaTeX を編集・作成するときは必ず `latex-report` スキルを起動する
- Word 提出が必要なときは必ず `word-report` スキルを起動する
- 新しい実験フォルダを作るときは必ず `new-experiment` スキルを起動する
- 明示的に求められない限り `latexmk` を実行しない
- 近似曲線の係数を推測・補完しない（Excel の LINEST で算出してユーザーから受け取る）

## スキル起動トリガー早見表

| ユーザーの言葉 | 起動するスキル |
|--------------|--------------|
| 「LaTeXで書いて」「グラフを書いて」「.texを編集して」 | `latex-report` |
| 「Wordで提出したい」「docxにして」 | `word-report` |
| 「実験の準備をして」「新しい実験フォルダを作って」 | `new-experiment` |
