# API契約

[全体目次](../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| [openapi.json](openapi.json) | API仕様の原本 |
| `README.md` | 契約の所有者・更新方法 |

## 追加方法・配置ルール

提供側と契約を合意し、破壊的変更をレビューする。生成物はここに置かない。

必要になった時点で設定・実装を追加し、関連するCI検証を行う。表には拡張時の配置例を含む。

## 関連チートシート

[api-contract-first](../cheatsheets/api-contract-first.md)

この階層の実装　[openapi.json](openapi.json)。
