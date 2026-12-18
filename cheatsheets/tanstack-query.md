# TanStack Query

[目次](../README.md) | 配置: `features/*/queries, shared/api`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| queryKey に取得条件を含める | 固定キーで異なる条件を取得 |
| staleTime と gcTime を区別 | 401/403 を無条件 retry |
| mutation 成功後に関連 query を無効化 | 取得データを store に複製 |
| AbortSignal を通信に渡し HTTP エラーを throw | render ごとに QueryClient を生成 |

**理由:** v5 系では既定で stale、非アクティブ cache は通常5分、クライアント query の失敗は通常3回 retry。用途に合わせる。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
const users = useQuery({
  queryKey: ['users', page],
  queryFn: ({ signal }) => fetchUsers(page, signal),
  staleTime: 60_000,
});
// mutation 成功時: await queryClient.invalidateQueries({ queryKey: ['users'] });
```

## Checklist

- [ ] queryKey に取得条件を含める
- [ ] staleTime と gcTime を区別
- [ ] mutation 成功後に関連 query を無効化
- [ ] AbortSignal を通信に渡し HTTP エラーを throw

## References

- https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults
- https://tanstack.com/query/latest/docs/framework/react/guides/query-keys

## 要件が「サーバー側で名簿を検索」に変わったとき

現在のSPAは一覧を取得し、検索語で画面内の行を絞る。データがページ単位になれば、画面が持つ行数と全件数は別になる。APIの応答に全件数を含め、検索語とページ番号を一覧キーに含める。たとえば「佐藤」の1ページ目と「山田」の1ページ目には別の結果を保存する。

「さ」→「さと」と続けて入力し、古い要求を遅らせて試す。最後に「さと」の結果が出るかを見る。現行の usersQueries は signal を listUsers に渡し、その先で生成した通信関数へ渡している。検索用APIを追加する場合もこの経路を維持し、キャッシュキーの区別と通信のキャンセルを別々に確認する。
