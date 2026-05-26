# 図（figure）の書き方

## 単一画像

```latex
\begin{figure}[H]
  \centering
  \includegraphics[width=0.7\linewidth]{filename.jpg}
  \caption{キャプション\cite{参照キー}}
  \label{fig:label}
\end{figure}
```

## 回路図（CircuiTikZ 等の外部ソフト出力）

**tikzpicture の中身は編集・生成しない。figure 環境（キャプション・ラベル）のみ管理する。**

```latex
\begin{figure}[H]
  \centering
  \begin{tikzpicture}[transform shape]
    % ここに外部ソフトが出力した tikzpicture の中身を貼り付ける
  \end{tikzpicture}
  \caption{○○試験の回路}
  \label{fig:circuit-xxx}
\end{figure}
```

## 横並び2枚（minipage）

```latex
\begin{figure}[H]
  \centering
  \begin{minipage}{0.45\linewidth}
    \centering
    \includegraphics[width=\linewidth]{left.jpg}
    \caption{左の図}
    \label{fig:left}
  \end{minipage}
  \hfill
  \begin{minipage}{0.45\linewidth}
    \centering
    \includegraphics[width=\linewidth]{right.jpg}
    \caption{右の図}
    \label{fig:right}
  \end{minipage}
\end{figure}
```

## 参考文献

```latex
\begin{thebibliography}{9}
  \bibitem{キー}
  著者名, タイトル, 出版社, 都市, (年), p.XX-XX
\end{thebibliography}
```

本文中での引用: `\cite{キー}`
