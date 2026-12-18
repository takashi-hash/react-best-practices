# TypeScript

[目次](../README.md) | 配置: `tsconfig.json, features/*/types`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| strict を有効にする | any の常用 |
| 外部値は unknown から検証 | as による検証の省略 |
| 判別可能な union で状態を表す | 矛盾する boolean の組み合わせ |
| 型は利用箇所の近くに置く | 同じ型の手動重複 |

**理由:** コンパイル時に不正な状態を排除する。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
type Result = { ok: true; value: string } | { ok: false; error: Error };
function message(r: Result) {
  return r.ok ? r.value : r.error.message;
}
```

## Checklist

- [ ] strict を有効にする
- [ ] 外部値は unknown から検証
- [ ] 判別可能な union で状態を表す
- [ ] 型は利用箇所の近くに置く

## References

- https://www.typescriptlang.org/docs/handbook/2/narrowing.html
