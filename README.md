# automatic-report-machine (Word only)

理工学系実験レポートを Claude Code で半自動作成するためのリポジトリテンプレートです。

**Word (.docx) 提出専用**のワークフローです。LaTeX は不要です。

## リポジトリ構成

```
automatic-report-machine/
├── .claude/
│   ├── settings.json              ← Claude Code 共通設定
│   └── skills/
│       ├── word-report/           ← Word レポート作成スキル
│       └── new-experiment/        ← 実験フォルダ作成スキル
├── tex-common/                    ← Word 共通リソース
│   ├── template.docx              ← Word テンプレート（要生成）
│   ├── word-style-guide.md        ← Word 体裁定義
│   ├── template-spec.md           ← template.docx 作成指示書
│   └── make_template.py           ← template.docx 生成スクリプト
├── .gitignore
├── CLAUDE.md
└── XX.experiment_name/            ← 実験フォルダ（複数）
    ├── AGENTS.md
    ├── word_draft.md              ← Claude Code が生成する組み立て指示書
    ├── data/                      ← CSV などの測定データ
    ├── figures/                   ← グラフ PNG
    └── materials/                 ← 実験テキスト PDF 等
```

## セットアップ

### 必要なソフトウェア

| ソフトウェア | 用途 |
|---|---|
| [Claude Code](https://github.com/anthropics/claude-code) | AI支援執筆 |
| Microsoft Word | レポート作成 |
| Python（uv 推奨） | template.docx 生成（初回のみ） |

### Word テンプレート生成（初回のみ）

```bash
cd tex-common
uv run --with python-docx python make_template.py
```

生成した `template.docx` を `tex-common/` に置く。

または `tex-common/template-spec.md` を Claude in Word に渡して手動作成してもよい。

## 新しい実験を始めるとき

Claude Code をリポジトリルートで起動して：

```
実験の準備をして
```

→ フォルダ作成まで一括で完了。
PDF 資料を `materials/` に置いてから実行すると Excel 仕様書も生成される。

## Word レポート作成ワークフロー

```
[フェーズ1] 実験内容を把握（AGENTS.md・materials/ PDF を読む）
    ↓
[フェーズ2-A] word-report スキルが word_draft.md を生成
    ↓
[フェーズ2-B] word_draft.md を Claude in Word（template.docx ベース）に渡す
    ↓
[フェーズ2-C] グラフ PNG を手動挿入（<!-- INSERT --> マーカー位置）
```

Claude Code に「レポートを書いて」または「Wordで提出したい」と伝えると `word-report` スキルが起動します。

## グラフ PNG の用意

グラフはユーザーが用意して `figures/` フォルダに置いてください。
- Excel でグラフを作成 → 「図として保存」で PNG 出力
- matplotlib 等のスクリプトで PNG 生成

## ライセンス

MIT
