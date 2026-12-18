# React Hook Form

[目次](../README.md) | 配置: `features/*/components, shared/components/forms`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| defaultValues を明示 | 全入力を別 state に複製 |
| Zod resolver で入力を検証 | 背景 refetch で編集中の値を上書き |
| 送信 Promise を await | Controller と register の二重登録 |
| useWatch/useFormState で購読範囲を限定 | サーバー検証を省略 |

**理由:** 入力と送信状態を一元化し、不要な描画を抑える。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
const form = useForm<{ email: string }>({
  defaultValues: { email: '' },
  resolver: zodResolver(z.object({ email: z.email() })),
});
// handleSubmit(async values => { await save(values); })
```

## Checklist

- [ ] defaultValues を明示
- [ ] Zod resolver で入力を検証
- [ ] 送信 Promise を await
- [ ] useWatch/useFormState で購読範囲を限定

## References

- https://react-hook-form.com/docs/useform
- https://react-hook-form.com/docs/useformstate
