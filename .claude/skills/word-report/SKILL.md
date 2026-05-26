---
name: word-report
description: >
  Word (.docx) 提出用レポートを生成するスキル。ユーザーが「このレポートをWordで提出したい」
  「Word提出用レポートを作って」「.docxを生成して」「docxにして」「Wordで出す」と言ったら必ず使う。
  【重要】main.tex でレポートを完成させてから Word 変換を行う。main.tex 作成中は
  latex-report スキルを最優先にし、Word 変換を考慮して LaTeX の品質を妥協しないこと。
---

# Word Report スキル

## 絶対に守るルール（見落とし厳禁）

> 実行中に飛ばしやすい箇所。毎ステップ前に確認すること。

1. **ステップ0を必ず実施**：`word_draft.md` を書く前に main.tex の全数式を列挙し番号を確定する。
2. **数式 standalone に `_header.tex`・`standalone_header.tex` を使わない**：`\usepackage{amsmath}` のみ。
3. **CSV パスを修正**：`data/foo.csv` → `../data/foo.csv`（`figures/` から見た相対パス）。
4. **キャプション位置**：図は INSERT マーカーの**下**、表は INSERT マーカーの**上**。
5. **INSERT マーカーの前後に空行**を必ず入れる。
6. **フェーズ2-B の指示文に「数式エディタ（LaTeX 入力モード）で入力」と明示する**。

---

## ワークフロー

```text
フェーズ1: main.tex 完成（latex-report スキルに従う）
    ↓
フェーズ2-A: word_draft.md + standalone TeX を作成（Claude Code）
    ↓
フェーズ2-B: Claude in Word で本文・見出し・インライン数式を入力（ユーザー操作）
    ↓
フェーズ2-C: PNG を手動挿入（ユーザー操作）
```

---

## フェーズ1：main.tex の確認

- 全セクションの本文が揃っているか
- `latexmk` でエラーなくビルドできるか

main.tex が未完成なら LaTeX 執筆を先に完了させるよう促す。

---

## フェーズ2-A：word_draft.md + standalone 作成

### ステップ0（ファイルを1つも書く前に完了）

main.tex を先頭から末尾まで走査し、**全数式**（`\begin{equation}`・`\begin{align}`・`\[...\]`）を出現順にリストアップして番号を確定する。

```
出現順　\label        ファイル名      式番号
1       eq:emf        eq_emf.tex      式(1)
2       eq:xxx        eq_xxx.tex      式(2)
...（最後まで列挙）
```

合わせて `\heqref{}`・`\hfigref{}`・`\htabref{}` の参照先ラベルが存在するか確認。ずれがあればユーザーに通知し、word_draft.md には正しい番号を直接記入する。

### word_draft.md の書式

出力先：`XX.experiment_name/word_draft.md`

冒頭に「template.docx をベース、word-style-guide.md に従う」旨を記載。
詳細書式は `tex-common/word-style-guide.md` の「`.md` 組み立て指示書の書式」に準拠。

| 要素 | 記法 |
|------|------|
| 本文 | 日本語テキストそのまま |
| インライン数式 | `$V_R$` 形式（LaTeX 記法） |
| display 数式 | `<!-- INSERT: figures/eq_xxx.png \| 式(N) \| 中央寄せ -->` |
| 図 | `<!-- INSERT: figures/fig_xxx.png \| カラム幅 -->`（次行にキャプション） |
| 表 | キャプション行 → `<!-- INSERT: figures/tab_xxx.png \| カラム幅 -->` |
| Markdown の表 | **使わない**（表も PNG として生成） |

末尾に「図・数式・表 PNG 挿入リスト」テーブルをまとめて記載。

### Standalone TeX テンプレート

**数式（`figures/eq_*.tex`）**：
```latex
\documentclass[border=4pt]{standalone}
\usepackage{amsmath}
\begin{document}
\[
  % main.tex から抽出した数式
\]
\end{document}
```

**グラフ（`figures/fig_*.tex`）**：
```latex
\documentclass[border=4pt]{standalone}
\input{_header.tex}
\begin{document}
\begin{tikzpicture}
\begin{axis}[myreportstyle, xlabel={...}, ylabel={...}]
  % main.tex から抽出した axis 内容（width 指定は削除）
\end{axis}
\end{tikzpicture}
\end{document}
```

**表（`figures/tab_*.tex`）**：
```latex
\documentclass[border=4pt]{standalone}
\usepackage{luatexja}
\usepackage{booktabs}
\usepackage{siunitx}
\sisetup{detect-all, output-decimal-marker={.}}
\begin{document}
\begin{tabular}{...}
  \toprule
  列1 & 列2 \\ \midrule
  値  & 値  \\ \bottomrule
\end{tabular}
\end{document}
```

### PNG 生成

```powershell
./export_figs.ps1 -Experiment XX.experiment_name
```

> lualatex が "Non-PDF special ignored!" で exit 1 になっても PDF が生成されていれば成功。

---

## フェーズ2-B：Claude in Word への渡し方

1. `tex-common/template.docx` を開く
2. 以下の指示文と `word_draft.md` の内容を Claude in Word に渡す：

```
以下の .md 指示書に従い、現在開いている template.docx をベースに
Word レポートを作成してください。体裁は tex-common/word-style-guide.md に定義された通りです。
<!-- INSERT --> マーカーの位置は空欄のまま残してください（手動で画像を挿入します）。
インライン数式（$...$ で囲まれた部分）は必ず Word の数式エディタ（LaTeX 入力モード）で入力してください。プレーンテキストとして入力しないでください。

【word_draft.md の内容をここに貼る】
```

---

## フェーズ2-C：PNG の手動挿入

`.md` の INSERT マーカーに従い、ユーザーが Word に直接挿入する。

| 種類 | サイズ目安 | 配置 |
|------|-----------|------|
| 数式 PNG | 高さ 約 1.0–1.5 cm（幅は自動） | 中央寄せ・式番号をタブ区切りで右端 |
| グラフ PNG | 幅 約 7.5 cm | 中央寄せ |

---

## テンプレート・スタイルガイド

| ファイル | 場所 | 用途 |
|---------|------|------|
| `template.docx` | `tex-common/` | Word 作成のベース（スタイル設定済み） |
| `word-style-guide.md` | `tex-common/` | 体裁定義（フォント・余白・数式サイズ等） |

---

## よくある問題

| 症状 | 対処 |
|------|------|
| standalone の `\[` が効かない | 数式 standalone から `\input{...}` を削除し `\usepackage{amsmath}` のみにする |
| lualatex が exit 1 | PDF が生成されていれば正常（Non-PDF special 警告は無視） |
| CSV が読めない | `data/foo.csv` → `../data/foo.csv` に修正 |
| `\columnwidth` が未定義 | standalone から `width=...` 指定を削除 |
| PNG が粗い | `./export_figs.ps1 -Dpi 300` で再生成 |
| 式番号がずれる | ステップ0の列挙をやり直す |
| 図キャプションが上に出る | 図：マーカー**下**、表：マーカー**上** |
| `\heqref{}` が `??` になる | main.tex のラベルバグ。word_draft.md では正しい番号を直記 |
| インライン数式が添え字なし | フェーズ2-B の指示文に数式エディタ使用を明示する |
| INSERT マーカーが見つけにくい | マーカー前後に空行を入れる |
