# 認証のhooks

配置先: `src/features/auth/hooks/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [useSession.ts](useSession.ts) | セッション復元と認証状態の共有 |

## 依存ルール

機能内 queries・domain・shared。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. React の状態・副作用・購読を扱う認証処理に、画面から切り出せる責務があるときに追加する。たとえば、認証セッションの変更を購読し、画面に最新の状態を返す処理を一つの Hook にまとめる。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 純粋関数の Hook 化
- Query の薄い無意味なラッパー

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [hooks](../../../../cheatsheets/hooks.md)

この階層の実装　[useSession.ts](useSession.ts)。
