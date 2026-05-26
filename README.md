# automatic-report-machine

理工学系実験レポートを Claude Code で半自動作成するためのリポジトリテンプレートです。

LuaLaTeX による PDF 提出と Word (.docx) 提出の両方に対応しています。

## リポジトリ構成

```
automatic-report-machine/
├── .claude/
│   ├── settings.json              ← Claude Code 共通設定
│   └── skills/
│       ├── latex-report/          ← LaTeX 編集スキル
│       ├── word-report/           ← Word 変換スキル
│       └── new-experiment/        ← 実験フォルダ作成スキル
├── tex-common/                    ← スタイルファイル・Word 共通リソース
│   ├── myreport.cls               ← 2カラム和文レポートクラス
│   ├── myreport.sty               ← pgfplots・siunitx 等パッケージ集
│   ├── cover.tex                  ← 表紙テンプレート
│   ├── standalone_header.tex      ← standalone グラフ共通ヘッダ
│   ├── word-style-guide.md        ← Word 体裁定義
│   ├── template-spec.md           ← template.docx 作成指示書
│   └── make_template.py           ← template.docx 生成スクリプト
├── export_figs.ps1                ← standalone → PNG 変換スクリプト
├── .gitignore
├── CLAUDE.md
└── XX.experiment_name/            ← 実験フォルダ（複数）
    ├── .latexmkrc
    ├── AGENTS.md
    ├── main.tex
    ├── data/
    ├── figures/                   ← Word 提出時のみ（standalone TeX/PNG）
    └── materials/
```

## セットアップ

### 必要なソフトウェア

| ソフトウェア | 用途 |
|---|---|
| [Claude Code](https://github.com/anthropics/claude-code) | AI支援執筆 |
| TeX Live 2024 以降（LuaLaTeX 必須） | LaTeX コンパイル |
| latexmk | ビルド管理 |
| poppler (`pdftoppm`) | PNG 出力（Word 提出時のみ） |

### Word テンプレート生成

```bash
cd tex-common
uv run --with python-docx python make_template.py
```

生成した `template.docx` を `tex-common/` に置く。

## 新しい実験を始めるとき

Claude Code をリポジトリルートで起動して：

```
実験の準備をして
```

→ フォルダ作成・`main.tex` テンプレート生成まで一括で完了。
PDF 資料を `materials/` に置いてから実行すると Excel 仕様書も生成される。

### 手動でやる場合

| やること | コマンド |
|---|---|
| 新実験フォルダを作る | 「新しい実験フォルダを作って」（`new-experiment` スキル） |
| LaTeX 編集 | 「〜をLaTeXで書いて」（`latex-report` スキル） |
| Word 生成 | 「このレポートをWordで提出したい」（`word-report` スキル） |

## Word 提出ワークフロー

一部の実験は Word (.docx) 提出が必要。**main.tex を正本として完成させてから Word に変換する。**

```
[フェーズ1] latex-report スキルで main.tex を完成させる
    ↓
[フェーズ2-A] word-report スキルが word_draft.md + standalone TeX を生成
    ↓
[フェーズ2-B] word_draft.md を Claude in Word（template.docx ベース）に渡す
    ↓
[フェーズ2-C] PNG を手動挿入（<!-- INSERT --> マーカー位置）
```

## PNG 生成（Word 提出時）

```powershell
# リポジトリルートから
./export_figs.ps1 -Experiment XX.experiment_name

# 実験フォルダ内から
../export_figs.ps1
```

## LaTeX ビルド

各実験フォルダで：

```sh
latexmk main.tex
```

`.latexmkrc` が `tex-common/` を自動参照するので、スタイルファイルのコピーは不要。

## スタイルファイルの運用

- 正本は `tex-common/` に集約。**各実験フォルダにコピーしない**
- `.latexmkrc` で `TEXINPUTS=.;../tex-common;` を設定し参照

## ライセンス

MIT
