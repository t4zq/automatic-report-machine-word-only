---
name: word-report
description: >
  Word (.docx) レポートを直接生成するスキル。ユーザーが「レポートを書いて」
  「Word提出用レポートを作って」「.docxを生成して」「docxにして」「Wordで出す」
  「word_draft を作って」と言ったら必ず使う。LaTeX は不要。
---

# Word Report スキル

## 絶対に守るルール（見落とし厳禁）

1. **数式は Word 数式エディタ指示のみ**：standalone TeX を作らない。`$...$` 記法で `word_draft.md` に書き、Claude in Word に数式エディタ入力を指示する。
2. **表は Word ネイティブ**：表 PNG を作らない。`word_draft.md` に Markdown 表を書き、Claude in Word に Word 表として入力させる。
3. **グラフだけ PNG**：測定データのグラフは PNG をユーザーが用意し、INSERT マーカーで配置位置を示す。
4. **キャプション位置**：図は INSERT マーカーの**下**、表は INSERT マーカーの**上**。
5. **INSERT マーカーの前後に空行**を必ず入れる。
6. **フェーズ2-B の指示文に「数式エディタ（LaTeX 入力モード）で入力」と明示する**。

---

## ワークフロー

```text
フェーズ1: 実験内容の把握（AGENTS.md・materials/ PDF を読む）
    ↓
フェーズ2-A: word_draft.md + グラフ PNG 挿入指示を作成（Claude Code）
    ↓
フェーズ2-B: Claude in Word で本文・見出し・インライン数式・表を入力（ユーザー操作）
    ↓
フェーズ2-C: グラフ PNG を手動挿入（ユーザー操作）
```

---

## フェーズ1：実験内容の把握

開始前に以下を読む（省略しない）：

1. ルート `AGENTS.md`（存在する場合）
2. 実験フォルダの `AGENTS.md`
3. `materials/` 内の PDF や資料

内容が揃っていない場合はユーザーに不足情報を確認してから進む。

---

## フェーズ2-A：word_draft.md の作成

### word_draft.md の書式

出力先：`XX.experiment_name/word_draft.md`

冒頭に「template.docx をベース、word-style-guide.md に従う」旨を記載。
詳細書式は `tex-common/word-style-guide.md` の「`.md` 組み立て指示書の書式」に準拠。

| 要素 | 記法 |
|------|------|
| 本文 | 日本語テキストそのまま |
| インライン数式 | `$V_R$` 形式（LaTeX 記法） |
| display 数式 | `$$\frac{V}{R} = I$$`（番号付き：末尾に `...(N)` を右寄せで） |
| グラフ図 | `<!-- INSERT: figures/fig_xxx.png \| カラム幅 -->`（次行にキャプション） |
| 表 | キャプション行 → Markdown 表（`| 列1 | 列2 |` 形式） |

末尾に「グラフ PNG 挿入リスト」テーブルをまとめて記載。

### display 数式の書き方

```markdown
$$
\frac{V}{R} = I
$$
...(1)
```

フェーズ2-B で Claude in Word は `$$...$$` を数式エディタ（LaTeX 入力モード）で入力し、
式番号 `(1)` をタブ区切りで右端に配置する。

### グラフ PNG が未用意の場合

`figures/fig_xxx.png` のプレースホルダーで `word_draft.md` を書き、
`【グラフ PNG が必要なファイル一覧】` をまとめてユーザーに通知する。

---

## フェーズ2-B：Claude in Word への渡し方

1. `tex-common/template.docx` を開く
2. 以下の指示文と `word_draft.md` の内容を Claude in Word に渡す：

```
以下の .md 指示書に従い、現在開いている template.docx をベースに
Word レポートを作成してください。体裁は tex-common/word-style-guide.md に定義された通りです。
<!-- INSERT --> マーカーの位置は空欄のまま残してください（手動で画像を挿入します）。
インライン数式（$...$ で囲まれた部分）は必ず Word の数式エディタ（LaTeX 入力モード）で入力してください。
display 数式（$$...$$）も数式エディタで入力し、式番号をタブ区切りで右端に配置してください。
表は Word のネイティブ表として作成してください。

【word_draft.md の内容をここに貼る】
```

---

## フェーズ2-C：グラフ PNG の手動挿入

`.md` の INSERT マーカーに従い、ユーザーが Word に直接挿入する。

| 種類 | サイズ目安 | 配置 |
|------|-----------|------|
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
| インライン数式が添え字なし | フェーズ2-B の指示文に数式エディタ使用を明示する |
| INSERT マーカーが見つけにくい | マーカー前後に空行を入れる |
| 式番号がずれる | word_draft.md の `...(N)` 連番を見直す |
| 図キャプションが上に出る | 図：マーカー**下**、表：マーカー**上** |
| グラフ PNG がない | フェーズ2-A でプレースホルダー挿入、PNG 一覧をユーザーに通知 |
