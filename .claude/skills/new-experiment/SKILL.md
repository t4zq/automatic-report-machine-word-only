---
name: new-experiment
description: >
  実験レポートリポジトリに新しい実験フォルダをセットアップし、必要に応じて
  Excel 仕様書（excel_spec.md）を生成するスキル。「新しい実験フォルダを作って」
  「次の実験の準備をして」「Excel 仕様書を作って」「excel_spec を生成して」などで必ず使う。
  実験番号・実験名・新規実験準備の話題が出たら積極的に使う。
---

# New Experiment スキル

## 禁止事項

- スタイルファイル（`myreport.cls` / `myreport.sty` / `cover.tex`）を実験フォルダへコピーしない
- `.claude/settings.json` を実験フォルダへ作らない
- `**/.claude/settings.local.json` を作成・コミットしない
- ユーザーが明示しない限り git 操作しない

## パス規則

| 場所 | TEXINPUTS |
|------|-----------|
| 実験フォルダ直下 | `.;../tex-common;` |
| `preparation/` など 1 階層深い場所 | `.;../../tex-common;` |

## フォルダ作成

不明な場合のみ確認する：実験番号・フォルダ名・実験タイトル（日本語）。

標準構成：

```text
XX.experiment_name/
├── .latexmkrc
├── AGENTS.md
├── main.tex
├── data/.gitkeep
└── materials/.gitkeep
```

テンプレートは `assets/` から使い、以下を置換する：

| プレースホルダー | 内容 |
|---|---|
| `{{EXPERIMENT_NUMBER}}` | 実験番号 |
| `{{EXPERIMENT_TITLE}}` | 実験タイトル日本語 |
| `{{STUDENT_NAME}}` | 氏名（不明なら `氏名` のまま残す） |
| `{{STUDENT_ID}}` | 学籍番号（不明なら `学籍番号` のまま残す） |
| `{{STUDENT_GROUP}}` | 班名（不明なら `班名` のまま残す） |
| `{{EXPERIMENT_DATE}}` | 実験日（不明なら `20XX年XX月XX日`） |
| `{{SUBMISSION_DATE}}` | 提出日（不明なら `20XX年XX月XX日`） |

作成後：ファイル一覧を表示し、PDF を `materials/` に置くよう案内する。

## Excel 仕様書生成

`excel_spec.md` を実験フォルダ内に生成する。

読む順序（省略しない）：

1. ルート `AGENTS.md`（共通ルール・あれば）
2. 実験フォルダの `AGENTS.md`
3. `materials/` 内 PDF — なければユーザーに追加を依頼して停止
4. 既存の `main.tex` / `data/`（あれば列構成の整合確認）

必須セクション：

1. シート構成
2. 各シートのレイアウト（セル位置・役割・書式）
3. 計算式一覧（実際の Excel 数式）
4. LINEST による最小二乗回帰（係数の受け渡し方法）
5. 入力規則・バリデーション（機器定格から導ける上下限）
6. CSV エクスポート想定（pgfplots が読む列名と順序）
7. Claude in Excel への補足指示

> **重要** Claude は測定データから近似係数を推測しない。係数は Excel の LINEST で算出し LaTeX/pgfplots へ渡す。

## 連続実行（「実験の準備をして」など）

1. 標準フォルダを作成する
2. `materials/` に PDF があるか確認する
3. PDF あり → `excel_spec.md` を生成する
4. PDF なし → フォルダ作成完了を報告し、PDF 追加後に Excel 仕様書を生成するよう案内する
