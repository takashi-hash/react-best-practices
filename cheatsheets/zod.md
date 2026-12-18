# Zod

[目次](../README.md) | 配置: `features/*/schemas, shared/schemas`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| API 境界で unknown を parse | as User で JSON を信用 |
| 失敗を扱うなら safeParse | 空文字の数値 coercion を無検討で許可 |
| z.input と z.output を変換時に区別 | 型と schema の手動重複 |
| 非同期 refinement は async API を使う | クライアント検証だけに依存 |

**理由:** Zod 4 の schema は実行時の契約を表す。未知キーの扱いも明示する。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
const User = z.object({ id: z.string(), email: z.email() });
type User = z.infer<typeof User>;
const result = User.safeParse(raw);
if (!result.success) throw new Error('Invalid response');
const user = result.data;
```

## Checklist

- [ ] API 境界で unknown を parse
- [ ] 失敗を扱うなら safeParse
- [ ] z.input と z.output を変換時に区別
- [ ] 非同期 refinement は async API を使う

## References

- https://zod.dev/basics
- https://zod.dev/api
