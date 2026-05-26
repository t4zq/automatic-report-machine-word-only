# グラフ（pgfplots）の書き方

## 基本方針【必ず守る】

1. **データはディレクトリ内のCSVを参照する**（座標直接入力は使わない）
2. **データ点はマーカーのみ**（`smooth` 禁止、線で繋がない）
3. **近似曲線は係数をユーザーが指定する**（推測・補完しない）
4. 近似式の係数が未指定の場合は `TODO_a * x + TODO_b` とプレースホルダーを残す

## 基本テンプレート（CSVデータ読み込み）

```latex
\begin{figure}[H]
  \centering
  \begin{tikzpicture}
    \begin{axis}[
        myreportstyle,
        xlabel={x軸ラベル $[\si{単位}]$},
        ylabel={y軸ラベル $[\si{単位}]$},
        xmin=0, xmax=10,
        ymin=0, ymax=100,
        xtick={0,2,...,10},
        ytick={0,20,...,100},
        legend pos=north west,
      ]
      \addplot[only marks, color=black, mark=*, mark size=2pt]
        table[x index=0, y index=1, col sep=comma] {data.csv};
      \addlegendentry{凡例1}
      \addplot[only marks, color=black, mark=square*, mark size=2pt]
        table[x index=0, y index=2, col sep=comma] {data.csv};
      \addlegendentry{凡例2}
    \end{axis}
  \end{tikzpicture}
  \caption{グラフのキャプション}
  \label{fig:label}
\end{figure}
```

## 近似曲線を重ねる場合

```latex
% データ点
\addplot[only marks, color=black, mark=*]
  table[x index=0, y index=1, col sep=comma] {data.csv};
\addlegendentry{実測値}

% 近似曲線（係数はユーザー指定）
\addplot[color=black, thick, domain=0:10, samples=100] {2.34*x + 1.56};
\addlegendentry{近似直線}
```

## 双軸グラフテンプレート（y のスケールが大きく異なる場合）

```latex
\begin{figure}[H]
  \centering
  \begin{tikzpicture}
    %--- 左軸（y1, y2 用）---
    \begin{axis}[
        myreportstyle,
        name=leftaxis,
        yticklabel pos=left,
        width=\columnwidth, height=0.75\columnwidth,
        xlabel={x軸 $[\si{単位}]$},
        ylabel={y1ラベル $[\si{単位}]$, y2ラベル $[\si{単位}]$},
        xmin=0, xmax=10,
        ymin=0, ymax=100,
        xtick={0,2,...,10},
        ytick={0,20,...,100},
        legend cell align=left,
        legend style={anchor=north west, at={(0.02,0.98)},
          legend columns=3, font=\footnotesize,
          /tikz/every even column/.append style={column sep=0.5em}},
      ]
      \addplot[only marks, color=black, mark=*, mark size=2pt]
        table[x index=0, y index=1, col sep=comma]{data.csv};
      \addlegendentry{y1の凡例}
      \addplot[color=black, thick, solid, domain=0:10, samples=100, forget plot]
        {TODO_a*x + TODO_b};

      \addplot[only marks, color=black, mark=square*, mark size=2pt]
        table[x index=0, y index=2, col sep=comma]{data.csv};
      \addlegendentry{y2の凡例}
      \addplot[color=black, thick, solid, domain=0:10, samples=100, forget plot]
        {TODO_c*x + TODO_d};

      % 右軸の凡例を手動宣言
      \addlegendimage{only marks, color=black, mark=triangle*, mark size=3pt}
      \addlegendentry{y3の凡例}
      \addlegendimage{color=black, thick, dotted}
    \end{axis}

    %--- 右軸（y3 用）---
    \begin{axis}[
        myreportstyle,
        yticklabel pos=right,
        width=\columnwidth, height=0.75\columnwidth,
        at={(leftaxis.south east)}, anchor=south east,
        xmin=0, xmax=10,
        ymin=0, ymax=5,
        ytick={0,1,...,5},
        ylabel={y3ラベル $[\si{単位}]$},
        ylabel near ticks,
        axis y line*=right,
        axis x line=none,
        tick pos=right,
      ]
      \addplot[only marks, color=black, mark=triangle*, mark size=3pt]
        table[x index=0, y index=3, col sep=comma]{data.csv};
      \addplot[color=black, thick, dotted, domain=0:10, samples=100, forget plot]
        {TODO_e*x + TODO_f};
    \end{axis}
  \end{tikzpicture}
  \caption{グラフのキャプション}
  \label{fig:label}
\end{figure}
```

> `forget plot` を近似曲線に付けると凡例に追加されない。双軸テンプレートの `width`/`height` は `myreportstyle` のデフォルト値と一致させること。

## axis 設定値

サイズ・目盛り・グリッド等のデフォルトは `myreport.sty` の `myreportstyle` で定義する。
個々のグラフで `width` / `height` を書く必要はない。
双軸テンプレートのみ、2軸の重ね合わせ位置合わせのために明示指定が必要。

| 項目 | 設定値（myreportstyle で定義） |
|------|--------|
| サイズ | `width=\columnwidth, height=0.75\columnwidth` |
| 目盛り方向 | `tick align=inside` |
| 目盛り位置 | `tick pos=both` |
| 補助目盛り | `minor tick num=1` |
| グリッド | なし |
| 数値形式 | `scaled ticks=false`、precision=3（x）、precision=2（y） |

## マーカースタイル（白黒印刷対応）

```latex
% 系列1: 黒塗り丸
\addplot[only marks, color=black, mark=*, mark size=2pt] ...;
% 系列2: 黒塗り四角
\addplot[only marks, color=black, mark=square*, mark size=2pt] ...;
% 系列3: 黒塗り三角
\addplot[only marks, color=black, mark=triangle*, mark size=3pt] ...;
% 系列4: 黒塗りダイヤ
\addplot[only marks, color=black, mark=diamond*, mark size=3pt] ...;
% 系列5以降: 白抜きバージョン
```
