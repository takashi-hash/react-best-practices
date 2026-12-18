# ユーザー管理

配置先: `src/features/users/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

工程5では一覧と保存を実装し、工程6で編集中の切り替え確認を足します。検索語はページの useState、入力値はフォーム、編集中と切り替え待ちの相手はページの useReducer、取得済みの一覧はTanStack Queryが管理します。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `components/UserForm.tsx` | 追加・編集フォーム |
| `api/usersApi.ts` | 取得更新 |
| [queries/usersQueries.ts](queries/usersQueries.ts) | 一覧のキーと取得処理 |
| [queries/usersMutations.ts](queries/usersMutations.ts) | 保存後、一覧を無効化して再取得 |
| [schemas/userSchema.ts](schemas/userSchema.ts) | 入力とAPI応答の検証 |
| [editorReducer.ts](editorReducer.ts) | 選択・継続・破棄・終了で編集対象をどう変えるかを決める純粋関数 |
| `index.ts` | 公開 API |

## 依存ルール

shared と必要な機能の公開 API。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. schema、API、Query、UI の順で必要な部品を追加し、ページに接続する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 認証処理を再実装
- 取得結果を別 store にコピー

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [components/](components/README.md) — ユーザー管理のcomponents
- [hooks/](hooks/README.md) — ユーザー管理のhooks
- [api/](api/README.md) — ユーザー管理のapi
- [queries/](queries/README.md) — ユーザー管理のqueries
- [schemas/](schemas/README.md) — ユーザー管理のschemas
- [types/](types/README.md) — ユーザー管理のtypes
- [domain/](domain/README.md) — ユーザー管理のdomain
- [utils/](utils/README.md) — ユーザー管理のutils

## 関連チートシート

- [architecture](../../../cheatsheets/architecture.md)

## auth との境界

users は業務上のユーザー情報の一覧・詳細・更新等を担当する例であり、必須機能ではない。現在のセッションは auth の公開契約を利用し、認証処理を再実装しない。ユーザー更新の許可はサーバーで検証する。プロフィールや権限管理が独立した責務なら別 feature にしてよい。

この階層の実装　[index.ts](index.ts)、[editorReducer.ts](editorReducer.ts)。
