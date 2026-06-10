# Lazy K Sample

[Lazy K](https://github.com/msullivan/LazyK) の開発環境と、SKI コンビネータを用いたサンプルプログラム集です。

## 環境構築

Docker が必要です。

```bash
docker compose build
```

## 実行方法

```bash
# Unlambda 形式
docker compose run --rm -T lazy-k lazy hello_qiita.lazy < /dev/null

# 括弧記法（コンビネータ式）
docker compose run --rm -T lazy-k lazy hello_qiita_comb.lazy < /dev/null
```

どちらも `Hello, Qiita!` を出力します。

> stdin を `/dev/null` にリダイレクトしているのは、Lazy K プログラムが入力ストリームをリストの末尾として使うためです。stdin が EOF になると文字コード ≥ 256 が返り、リストが終端します。

## ファイル構成

```
.
├── Dockerfile              # Lazy K インタープリタ（lazy.cpp）をビルドするイメージ
├── docker-compose.yml      # 開発環境定義
├── hello_qiita.lazy        # "Hello, Qiita!" — Unlambda 形式（バッククォート記法）
├── hello_qiita_comb.lazy   # "Hello, Qiita!" — 括弧記法（コンビネータ式）
└── scripts/
    └── gen_string.py       # 任意の文字列を Unlambda 形式に変換するスクリプト
```

## Lazy K の記法

lazy.cpp は以下の複数記法をサポートします。

| 記法 | 適用演算子 | 例 |
|------|-----------|-----|
| Unlambda | `` ` `` | `` `sk `` |
| 括弧記法 | 隣接（左結合） | `(S K)` |
| Iota | `*` | `*ii` |
| Jot | なし | `01` の2進列 |

括弧記法では `(A B C)` = `((A B) C)`（左結合）、空白・改行・`#` コメントは無視されます。

## SKI コンビネータによる文字列出力の仕組み

文字列出力プログラムは以下の構造を持ちます。

```
compose(cons_head(c[0]), compose(cons_head(c[1]), ..., compose(cons_head(c[n-1]), I)...))
```

各コンポーネント：

| コンポーネント | SKI 式 | 括弧記法 |
|---------------|--------|---------|
| Church 数値 0 | K I | `(KI)` |
| succ | S(S(KS)K) | `((S(S(KS)K)) c(n-1))` |
| cons_head(h) | S(K(S(SI(Kh))))(K) | `(S(K(S(SI(Kh))))K)` |
| compose(f, g) | S(Kf)(g) | `(S(Kf)g)` |
