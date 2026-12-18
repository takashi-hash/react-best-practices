# レスポンシブ・折り返し

[目次](../README.md) | 配置: `layouts, shared/styles`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| Flex/Grid と可変幅を使う | 固定幅のみ |
| min-width: 0 で縮小を許す | 全体に overflow:hidden を適用 |
| 長い文字列は overflow-wrap | 端末名で幅を決める |
| 狭幅・拡大・長文で確認 | 文字切れを無視 |

**理由:** コンテンツの最小幅が親の幅を超える問題を防ぐ。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```css
/* CSS */
.row { display: flex; flex-wrap: wrap; gap: 1rem; }
.content { flex: 1 1 16rem; min-width: 0; overflow-wrap: anywhere; }
```

## Checklist

- [ ] Flex/Grid と可変幅を使う
- [ ] min-width: 0 で縮小を許す
- [ ] 長い文字列は overflow-wrap
- [ ] 狭幅・拡大・長文で確認

## References

- https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-wrap
- https://developer.mozilla.org/en-US/docs/Web/CSS/min-width
