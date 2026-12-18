# GitHub 設定

配置先: `.github/` ｜ [全体目次](../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `workflows/` | CI 定義 |

## 依存ルール

GitHub Actions。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. CI の設定を workflows に置く。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 秘密情報をコミット
- 実装コードを置く

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [workflows/](workflows/README.md) — CI

## 関連チートシート

- [ci-cd](../cheatsheets/ci-cd.md)
