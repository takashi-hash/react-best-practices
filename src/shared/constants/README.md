# 共通定数

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/constants/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `dateFormats.ts` | 表示形式 |
| `breakpoints.ts` | 共通幅設定 |

## 依存ルール

原則依存なし。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 複数箇所で意味が共通する定数だけ抽出する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 機能固有定数を集約
- 秘密情報を定数化

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [architecture](../../../cheatsheets/architecture.md)
