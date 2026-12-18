# React Router

[目次](../README.md) | 配置: `src/app/router, layouts, pages`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| SPA では Data Mode または Declarative Mode を選択 | Router を複数生成 |
| ネストルートと Outlet を利用 | 全遷移を独自 state で管理 |
| 検索条件は URL に保持 | loader と Query で同じデータを独立取得 |
| loader の signal と route error を扱う | 親 loader が子 loader を必ず先に保護すると仮定 |

**理由:** Data Mode の loader は並列実行され得る。認可は API 側でも必須。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
const router = createBrowserRouter([
  { path: '/', Component: AppLayout, children: [
    { index: true, Component: Home },
    { path: 'users', Component: UsersPage },
  ] },
]);
// AppLayout 内に <Outlet />
```

## Checklist

- [ ] SPA では Data Mode または Declarative Mode を選択
- [ ] ネストルートと Outlet を利用
- [ ] 検索条件は URL に保持
- [ ] loader の signal と route error を扱う

## References

- https://reactrouter.com/start/data/data-loading
- https://reactrouter.com/start/data/routing
