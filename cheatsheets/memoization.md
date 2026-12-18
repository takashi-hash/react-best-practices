# メモ化 / React Compiler

[目次](../README.md) | 配置: `components, hooks, build config`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| Compiler 導入時は新規コードの自動最適化を優先 | 全関数に useCallback |
| 未導入時は Profiler で計測後に memo 等を選ぶ | 軽い計算の無条件 useMemo |
| 既存メモ化の削除は検証する | メモ化を正しさの保証にする |
| 依存値を正しく列挙 | 比較関数で callback を無視 |

**理由:** メモ化には比較・保持コストがあり、Compiler の有無で判断が変わる。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
// Compiler 未導入で重い計算が計測された場合
const visible = useMemo(() => filterItems(items, term), [items, term]);
// NG: useMemo(() => 1 + 2, [])
```

## Checklist

- [ ] Compiler 導入時は新規コードの自動最適化を優先
- [ ] 未導入時は Profiler で計測後に memo 等を選ぶ
- [ ] 既存メモ化の削除は検証する
- [ ] 依存値を正しく列挙

## References

- https://react.dev/learn/react-compiler/introduction
- https://react.dev/reference/react/memo
