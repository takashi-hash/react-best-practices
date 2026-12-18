# 性能

[目次](../README.md) | 配置: `components, router, build config`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| Profiler とブラウザ計測でボトルネック特定 | 再描画回数だけを指標にする |
| ルート単位の遅延読み込み | 全コンポーネントを lazy 化 |
| 大規模一覧は仮想化を検討 | 無条件のメモ化 |
| 入力優先度と重い描画を分離 | 巨大な一覧を常に全描画 |

**理由:** 描画時間、通信、バンドル、ユーザー体感を分けて計測する。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
const deferredTerm = useDeferredValue(term);
// 入力は term、重い一覧の絞り込みは deferredTerm を利用
```

## Checklist

- [ ] Profiler とブラウザ計測でボトルネック特定
- [ ] ルート単位の遅延読み込み
- [ ] 大規模一覧は仮想化を検討
- [ ] 入力優先度と重い描画を分離

## References

- https://react.dev/reference/react/useDeferredValue
- https://react.dev/reference/react/Profiler
