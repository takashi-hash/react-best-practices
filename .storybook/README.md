# Storybook設定

[全体目次](../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| `main.ts` | framework・stories・addon設定 |
| [preview.ts](preview.ts) | アプリと共通のCSSを読み込む |

## 追加方法・配置ルール

Storyは各コンポーネントの隣に置く。本番APIや秘密情報を使わない。

必要になった時点で設定・実装を追加し、関連するCI検証を行う。表には拡張時の配置例を含む。

## 関連チートシート

[storybook](../cheatsheets/storybook.md)

この階層の実装　[main.ts](main.ts)、[preview.ts](preview.ts)。
