# アクセシビリティ

[目次](../README.md) | 配置: `shared/components, pages`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| ネイティブ HTML を優先 | div のクリックだけで操作 |
| 入力に label とエラー関連付け | placeholder のみをラベルにする |
| キーボードとフォーカスを確認 | outline を代替なしで削除 |
| 色だけで状態を伝えない | 自動検査だけで完了 |

**理由:** 支援技術とキーボードから操作できる UI にする。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
<label htmlFor='email'>メール</label>
<input id='email' type='email' aria-describedby='email-error' />
<p id='email-error'>メールアドレスを確認してください</p>
```

## Checklist

- [ ] ネイティブ HTML を優先
- [ ] 入力に label とエラー関連付け
- [ ] キーボードとフォーカスを確認
- [ ] 色だけで状態を伝えない

## References

- https://www.w3.org/WAI/WCAG22/quickref/
