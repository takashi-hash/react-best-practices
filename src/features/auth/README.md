# 認証機能

配置先: `src/features/auth/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `components/LoginForm.tsx` | 入力と送信 |
| `hooks/useSession.ts` | セッションの復元・状態更新 |
| `api/authApi.ts` | 認証通信 |
| `index.ts` | 公開 API |

## 依存ルール

shared と外部ライブラリ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. セッション取得・ログイン・ログアウトの契約を定義し、ガードから公開 Hook を使う。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- セッションを複数ストアへ複製
- クライアントだけで認可

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [components/](components/README.md) — 認証のcomponents
- [hooks/](hooks/README.md) — 認証のhooks
- [api/](api/README.md) — 認証のapi
- [queries/](queries/README.md) — 認証のqueries
- [schemas/](schemas/README.md) — 認証のschemas
- [types/](types/README.md) — 認証のtypes
- [domain/](domain/README.md) — 認証のdomain
- [utils/](utils/README.md) — 認証のutils

## 関連チートシート

- [authentication](../../../cheatsheets/authentication.md)

## users との境界

認証は本人確認、認可は操作許可の判定。auth はセッションの取得・終了を担当し、ユーザー一覧やプロフィール管理は users 等へ分離する。セッション確認中・未認証・通信失敗を区別し、401 と 403 を混同しない。ページガードは UX のためであり、API の認可はサーバーで実施する。ログアウト時はセッション失効と個人データのキャッシュ除去を検証する。

この階層の実装　[index.ts](index.ts)。
