# 共有クライアント状態

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/stores/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `uiStore.ts` | サイドバー設定 |
| `preferencesStore.ts` | 表示設定 |

## 依存ルール

shared のみ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 共有が必要な状態だけ定義し、selector で購読範囲を限定する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- Query データを複製
- 認証トークンを無検討で永続化

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [state-management](../../../cheatsheets/state-management.md)
