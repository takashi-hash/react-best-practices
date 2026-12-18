# ユーザー管理のqueries

配置先: `src/features/users/queries/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `usersQueries.ts` | queryKey と queryOptions |
| `usersMutations.ts` | 更新と無効化 |

## 依存ルール

機能内 api・TanStack Query。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 取得条件を key に含め、更新成功時に関連キャッシュを無効化する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 取得結果を store に複製
- 条件を key に含めない

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [tanstack-query](../../../../cheatsheets/tanstack-query.md)

この階層の実装　[usersMutations.ts](usersMutations.ts)、[usersQueries.ts](usersQueries.ts)。
