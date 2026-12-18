# 表示差分テスト

**拡張例（この階層は配置ガイドのみ）**

ログイン画面の画像比較は [ユーザー管理E2E](../e2e/users/directory.spec.ts) で実行し、[基準画像](../e2e/users/directory.spec.ts-snapshots/login-darwin.png) を同じ階層に保存する。

[全体目次](../../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| `login.visual.spec.ts` | ログイン画面差分 |
| `基準画像` | 承認済みの期待表示 |

## 追加方法・配置ルール

実行環境を固定し、基準画像更新は差分をレビューする。

必要になった時点で設定・実装を追加し、関連するCI検証を行う。ここに記載するファイルは例であり、実装済みではない。

## 関連チートシート

[visual-regression-testing](../../cheatsheets/visual-regression-testing.md)
