\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{myreport}[2025/05/13 Custom report class for electrical engineering experiments]

%======================================================================%
% ベースクラス
%======================================================================%
\LoadClass[a4paper,10pt,titlepage,twocolumn]{ltjsarticle}

%======================================================================%
% ページレイアウト
%======================================================================%
\RequirePackage[
  top=40mm,
  bottom=25mm,
  hmargin=16mm,
  columnsep=10mm,
  headsep=18.5mm,
  headheight=30pt
]{geometry}
%======================================================================%
% 日本語対応
%======================================================================%
\RequirePackage{luatexja-preset}

%======================================================================%
% ヘッダー・フッター
%======================================================================%
\RequirePackage{fancyhdr}
\fancypagestyle{fancy}{
  \fancyhf{}
  \lhead{%
    {\footnotesize\reportTitle\quad 実験日: \experimentDate\quad 提出日: \submissionDate}
  }
  \topskip=0pt
  \cfoot{\thepage}
  \renewcommand{\headrulewidth}{0.4pt}
}

%======================================================================%
% セクション見出しの書式（間隔・フォント）
%======================================================================%
\def\section{\@startsection{section}{1}{\z@}%
  {-3.5ex plus -1ex minus -.2ex}{2.3ex plus .2ex}{\large\bfseries}}
\def\subsection{\@startsection{subsection}{2}{\z@}%
  {-3.25ex plus -1ex minus -.2ex}{1.5ex plus .2ex}{\normalsize\bfseries}}
\def\subsubsection{\@startsection{subsubsection}{3}{\z@}%
  {-3.25ex plus -1ex minus -.2ex}{1.5ex plus .2ex}{\normalsize\bfseries}}

%======================================================================%
% セクション番号の形式（例: 1.  2.  ...）
%======================================================================%
\renewcommand{\thesection}{\arabic{section}.}

%======================================================================%
% 文献リスト（文　献 見出し、番号形式 (1)(2)...）
%======================================================================%
\renewenvironment{thebibliography}[1]{%
  \vspace{0.5\baselineskip}%
  \begin{center}
    {\hrulefill\quad\bfseries 文\quad 献\quad\hrulefill}
  \end{center}%
  \vspace{-0.5\baselineskip}%
  \list{(\arabic{enumiv})}{%
    \setcounter{enumiv}{0}%
    \renewcommand{\theenumiv}{\arabic{enumiv}}%
    \usecounter{enumiv}%
    \setlength{\itemsep}{0pt}%
    \setlength{\parsep}{0pt}%
    \setlength{\labelwidth}{2.5em}%
    \setlength{\labelsep}{0.5em}%
    \setlength{\leftmargin}{3em}%
  }%
  \sloppy\clubpenalty4000\widowpenalty4000%
}{%
  \endlist
}
