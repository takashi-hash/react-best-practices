# 契約テスト

**拡張例（この階層は配置ガイドのみ）**

[全体目次](../../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| `users.contract.test.ts` | 利用側契約 |
| `provider verification設定` | 提供側検証 |

## 追加方法・配置ルール

実APIの認可テストと区別する。提供側の検証が必要。

必要になった時点で設定・実装を追加し、関連するCI検証を行う。ここに記載するファイルは例であり、実装済みではない。

## 関連チートシート

[contract-testing](../../cheatsheets/contract-testing.md)
