# ユーザー管理のdomain

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/features/users/domain/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `usersPolicy.ts` | 純粋な業務判定 |
| `usersPolicy.test.ts` | 境界値テスト |

## 依存ルール

純粋型・純粋関数のみ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 業務ルールが存在する場合に追加し、入力から結果を返す。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- React・HTTP への依存
- クライアント判定を認可の根拠にする

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [architecture](../../../../cheatsheets/architecture.md)
