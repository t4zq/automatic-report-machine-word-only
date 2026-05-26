---
name: latex-report
description: >
  理工学系実験レポートの LaTeX ファイルを編集・作成するときに使うスキル。
  グラフ（pgfplots）・表・単位（siunitx）・数式・図・参考文献・myreport.cls / myreport.sty
  に従う体裁調整が対象。ユーザーが「LaTeXで書いて」「グラフのコードを書いて」
  「表を作って」「.texファイルを編集して」「レポートのテンプレート」と言ったら必ず使う。
  新規ファイル作成、既存ファイルへの追記、スタイル修正、コンパイルエラー修正も対象。
---

# LaTeX Report スキル

実験レポートの LaTeX を、リポジトリ標準の `tex-common/` と `myreport` 系スタイルに合わせて編集する。

## 開始時の必須手順

1. 対象実験フォルダの `AGENTS.md`、`main.tex`、`.latexmkrc` を読む
2. スタイルファイル（`myreport.cls` / `myreport.sty` / `cover.tex`）は `tex-common/` を正本とし、実験フォルダへコピーしない
3. LuaLaTeX 前提で書く

## 絶対NG（よく間違えるルール）

| NG | OK |
|----|----|
| `1A` / `1[A]` / 生の単位文字列 | `\SI{1}{\ampere}` |
| `\SI{1.5}{\ampere}` に `[]` を付ける | `\SI{1.5}{\ampere}`（数値に `[]` は付けない） |
| `$I_f$`（添字が斜体） | `$\subscript{I}{f}$` |
| `$R_g$`（添字が斜体） | `\subscript{R}{g}` |
| `図\ref{fig:xxx}` | `\hfigref{fig:xxx}` |
| `表\ref{tab:xxx}` | `\htabref{tab:xxx}` |
| `式(\ref{eq:xxx})` | `\heqref{eq:xxx}` |
| キャプション下に表 | キャプション上に表（`\caption` 先書き） |
| グラフに色を使う | 白黒マーカー区別 |
| グラフと同じデータを表にも載せる | グラフか表どちらか一方のみ |
| `\textbf{...}` / `\bfseries` | 使用禁止（太字強調しない） |
| `$\mu_0$`（添字斜体） | `$\subscript{\mu}{0}$` |
| CSVのデータ座標を直接入力 | CSVファイルを `table` コマンドで参照 |
| 近似曲線の係数を推測・補完する | 係数はユーザー指定（未定なら `TODO_a` を残す） |
| 本文の近似式に `(値 ± 不確かさ)` を書く | 本文は係数のみ、不確かさは脚注に書く |
| `smooth` でデータ点を結ぶ | `only marks`（マーカーのみ） |
| `\approx`（ニアリーイコール） | `\simeq` |
| 考察であいまい表現を使う | 数値・不確かさ・相対誤差を明示 |

## 基本ルール

- 単位: `\SI{}{}` / `\si{}` を使う。記号・軸・表ヘッダーには `[\si{...}]` を付ける
- 添字: 語略字添字は必ず `\subscript{記号}{添字}` を使う
- 参照: `\hfigref{}` / `\htabref{}` / `\heqref{}`
- 表のキャプションは上、図のキャプションは下
- pgfplots: 白黒印刷で判別できるマーカー・線種。データ点は `only marks`
- 測定データは CSV で管理し、pgfplots は CSV を参照
- 測定値は丸めない。計算結果の最終値は不確かさ1桁の位まで丸める

## 詳細リファレンス（必要なトピックのファイルだけ読む）

| トピック | ファイル |
|---------|---------|
| 単位・不確かさ・`\SI{}{}` | `references/units.md` |
| グラフ・pgfplots・双軸 | `references/graphs.md` |
| 表・tabular・全幅表 | `references/tables.md` |
| カスタムコマンド・`\subscript`・`\hfigref` | `references/commands.md` |
| 数式・有効数字 | `references/equations.md` |
| 図・回路図・minipage | `references/figures.md` |
| 考察の書き方・レポート構成 | `references/writing.md` |

## 検証

- 可能なら対象実験フォルダで `latexmk main.tex` を実行して確認する
- コンパイルできない環境では、変更箇所と未検証理由を報告する
