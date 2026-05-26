# カスタムコマンド一覧（myreport.sty）

## 参照コマンド（青色下線付きハイパーリンク）

```latex
\hfigref{fig:label}   % → 図1
\htabref{tab:label}   % → 表1
\heqref{eq:label}     % → 式(1)
```

**本文中で図・表・式を参照するときは必ずこれを使う。`\ref{}` 直接は使わない。**

ラベル命名規則: `eq:section-keyword` の形式で統一する。

## 添字コマンド

```latex
\subscript{記号}{添字}
% 例
\subscript{\mu}{0}   % μ₀（添字が正体 \mathrm）
\subscript{R}{g}     % R_g
\subscript{N}{sc}    % N_sc
\subscript{I}{f}     % I_f
```

物理量の添字（語略字）は必ず `\subscript` を使う。`$I_f$` は禁止。

## 和英混在スペース調整

```latex
\nxskip{図1}     % 和文に囲まれた「図1」の前後スペースを縮小
\nxskip{式(2)}
```

## 数式の式番号前ドット列

```latex
... \amsdots{50mm} \label{eq:foo}
```

## 指数表記のスペース詰め

同一行に複数の指数表記が並ぶとき `\!\times\!` で詰める。

```latex
% NG
\sqrt{(9.376)^{2} - (1.984)^{2}} \times 10^{-3}

% OK
\sqrt{(9.376)^{2}-(1.984)^{2}}\!\times\!10^{-3}
```
