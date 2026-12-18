# 生成APIコード

[全体目次](../../../../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| [directory.ts](directory.ts) | Orvalが生成する通信関数と型 |

## 追加方法・配置ルール

生成物は手編集せず、契約と生成設定を変更して再生成する。機能固有の変換はfeaturesに置く。

必要になった時点で設定・実装を追加し、関連するCI検証を行う。表には拡張時の配置例を含む。

## 関連チートシート

[api-code-generation](../../../../cheatsheets/api-code-generation.md)

この階層の実装　[directory.ts](directory.ts)。
