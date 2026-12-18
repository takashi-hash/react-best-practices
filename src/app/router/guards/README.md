# ページ保護

配置先: `src/app/router/guards/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

最小SPAで使用する実装と、規模に応じた拡張例を示す。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [RequireAuth.tsx](RequireAuth.tsx) | 復元済みの認証状態で Outlet の表示とログインへの遷移を切り替える |
| `RequireRole.tsx` | 拡張例。ロールを導入した場合の判定 |

## 依存ルール

features/auth の公開 API と shared UI。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 確認中、通信失敗、未認証、権限不足を区別し、許可時は Outlet を返す。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- localStorage のフラグを信用
- ガードだけで API を保護

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [authentication](../../../../cheatsheets/authentication.md)
