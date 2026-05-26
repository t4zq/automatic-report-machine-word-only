# 表（tabular）の書き方

## 体裁ルール

- **キャプションは必ず表の上**（`\caption` → `\begin{tabular}` の順）
- 罫線は `\hline` のみ（縦罫線は `|` で区切り）
- 単位は列ヘッダーに `$[\si{単位}]$` 形式で記載
- 位置は `[H]`（`float` パッケージ必須）
- **グラフにプロットしたデータは表に再掲しない**
- 列数が多く横長になる場合は `table*` で全幅表にする

## 基本テンプレート

```latex
\begin{table}[H]
  \centering
  \caption{表のキャプション（表の上に書く）}
  \label{tab:label}
  \begin{tabular}{c|ccc}
    \hline
    ヘッダ1 & ヘッダ2 $[\si{単位}]$ & ヘッダ3 & ヘッダ4 \\
    \hline
    データ1 & 値1 & 値2 & 値3 \\
    \hline
  \end{tabular}
\end{table}
```

## 全幅表（2カラムをまたぐ横長の表）

`table*` を使う。`[H]` は使用不可 → `[t]` を使う。

```latex
\begin{table*}[t]
  \centering
  \caption{表のキャプション}
  \label{tab:label}
  \footnotesize
  \begin{tabular}{c|ccccccc}
    \hline
    ヘッダ1 & ヘッダ2 & ヘッダ3 & ヘッダ4 & ヘッダ5 & ヘッダ6 & ヘッダ7 & ヘッダ8 \\
    \hline
    データ1 & 値1 & 値2 & 値3 & 値4 & 値5 & 値6 & 値7 \\
    \hline
  \end{tabular}
\end{table*}
```
